"""Built-in image viewer and editor: browse a folder's photos, zoom, crop,
rotate, flip, resize and export them — without leaving Galet.

Editing uses Pillow (bundled in the Flatpak). Without Pillow, or for formats
Pillow cannot read (HEIC…), the window still works as a plain viewer via
GdkPixbuf.
"""

import io
import os

import gi

gi.require_version("GdkPixbuf", "2.0")
from gi.repository import Adw, Gdk, GdkPixbuf, Gio, GLib, Gtk  # noqa: E402

from .i18n import _, ngettext  # noqa: E402
from .photoindex import PHOTO_EXTENSIONS  # noqa: E402

try:
    from PIL import Image, ImageOps
    PIL_OK = True
except ImportError:  # running from a checkout without Pillow installed
    Image = ImageOps = None
    PIL_OK = False

DISPLAY_MAX = 4096  # max pixels per side of the on-screen preview
MIN_CROP = 4  # smallest crop rectangle, in image pixels

SAVE_FORMATS = {
    ".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP",
    ".bmp": "BMP", ".tif": "TIFF", ".tiff": "TIFF", ".gif": "GIF",
}


# ------------------------------------------------------------- pure image logic

def folder_images(path):
    """Paths of the image files in the same folder, sorted by name."""
    folder = os.path.dirname(path) or "."
    try:
        names = sorted(os.listdir(folder))
    except OSError:
        return [path]
    paths = [os.path.join(folder, n) for n in names if n.lower().endswith(PHOTO_EXTENSIONS)]
    return paths or [path]


def is_editable(path):
    """True when Pillow can both read and write this file."""
    return PIL_OK and os.path.splitext(path)[1].lower() in SAVE_FORMATS


def load_image(path):
    """Open with Pillow, applying the EXIF orientation so what you see is what saves."""
    return ImageOps.exif_transpose(Image.open(path))


def apply_crop(image, box):
    return image.crop(box)


def apply_rotate(image, counterclockwise=True):
    return image.rotate(90 if counterclockwise else -90, expand=True)


def apply_flip(image, horizontal=True):
    mode = Image.FLIP_LEFT_RIGHT if horizontal else Image.FLIP_TOP_BOTTOM
    return image.transpose(mode)


def apply_resize(image, size):
    return image.resize(size, Image.LANCZOS)


def save_image(image, path, quality=95):
    """Write ``image`` to ``path``; the format comes from the file extension."""
    fmt = SAVE_FORMATS.get(os.path.splitext(path)[1].lower())
    if fmt is None:
        raise ValueError(f"unsupported format: {path}")
    if fmt == "JPEG" and image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    kwargs = {"quality": quality, "optimize": True} if fmt in ("JPEG", "WEBP") else {}
    image.save(path, fmt, **kwargs)


def pil_to_pixbuf(image):
    """PIL image → GdkPixbuf, downscaled for display when very large."""
    if max(image.size) > DISPLAY_MAX:
        image = image.copy()
        image.thumbnail((DISPLAY_MAX, DISPLAY_MAX), Image.LANCZOS)
    if image.mode not in ("RGB", "RGBA"):
        image = image.convert("RGBA" if "transparency" in image.info else "RGB")
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    loader = GdkPixbuf.PixbufLoader()
    loader.write(buffer.getvalue())
    loader.close()
    return loader.get_pixbuf()


# ------------------------------------------------------------------- the window

class _ResizeScrolledWindow(Gtk.ScrolledWindow):
    """ScrolledWindow with a callback on every new allocation (GTK4 has no
    size-allocate signal anymore)."""

    def __init__(self, on_resize, **kwargs):
        super().__init__(**kwargs)
        self._on_resize = on_resize

    def do_size_allocate(self, width, height):
        Gtk.ScrolledWindow.do_size_allocate(self, width, height)
        if self._on_resize is not None:
            self._on_resize()


class ImageWindow(Adw.ApplicationWindow):
    """Viewer + editor for one image, with previous/next navigation in its folder."""

    def __init__(self, app, galet_window, path):
        super().__init__(application=app, title=os.path.basename(path))
        self.add_css_class("galet-window")
        self.galet_window = galet_window
        self.settings = app.settings
        self.paths = folder_images(path)
        self.index = self.paths.index(path) if path in self.paths else 0
        self.path = self.paths[self.index]
        self.image = None  # PIL image being edited (None in viewer-only mode)
        self.editable = False
        self.dirty = False
        self.fit = True
        self.zoom = 1.0
        self._z = 1.0  # zoom actually applied (fit or manual)
        self.crop_mode = False
        self.crop_start = None
        self.crop_now = None
        self._in_size_allocate = False

        self.set_default_size(1000, 700)
        self._build_ui()
        self._setup_actions()
        self._setup_shortcuts()
        self._apply_window_buttons()
        self._settings_handler = self.settings.connect("changed", self._on_setting_changed)
        self.connect("close-request", self._on_close_request)
        self.connect("destroy", lambda *_a: self._disconnect_settings())
        self.load_current()

    def _apply_window_buttons(self):
        from . import themes

        self.header.set_decoration_layout(themes.decoration_layout(self.settings))

    def _on_setting_changed(self, _settings, key):
        if key in ("theme", "window_buttons", "window_controls") or key.startswith("custom_"):
            self._apply_window_buttons()

    def _disconnect_settings(self):
        if getattr(self, "_settings_handler", 0):
            self.settings.disconnect(self._settings_handler)
            self._settings_handler = 0

    # ------------------------------------------------------------------- UI

    def _build_ui(self):
        self.toast_overlay = Adw.ToastOverlay()
        view = Adw.ToolbarView()

        header = self.header = Adw.HeaderBar()
        nav = Gtk.Box(css_classes=["linked"])
        self.prev_button = Gtk.Button(icon_name="go-previous-symbolic", tooltip_text=_("Previous Image (←)"))
        self.next_button = Gtk.Button(icon_name="go-next-symbolic", tooltip_text=_("Next Image (→)"))
        self.prev_button.set_action_name("win.prev")
        self.next_button.set_action_name("win.next")
        nav.append(self.prev_button)
        nav.append(self.next_button)
        header.pack_start(nav)
        self.title_widget = Adw.WindowTitle()
        header.set_title_widget(self.title_widget)

        zoom_box = Gtk.Box(css_classes=["linked"], valign=Gtk.Align.CENTER)
        zoom_out = Gtk.Button(icon_name="zoom-out-symbolic", tooltip_text=_("Zoom Out (−)"),
                              action_name="win.zoom-out")
        self.zoom_label = Gtk.Label(label="100 %", width_chars=5, css_classes=["dim-label", "caption"])
        zoom_in = Gtk.Button(icon_name="zoom-in-symbolic", tooltip_text=_("Zoom In (+)"),
                             action_name="win.zoom-in")
        zoom_fit = Gtk.Button(icon_name="zoom-fit-best-symbolic", tooltip_text=_("Fit to Window (0)"),
                              action_name="win.zoom-fit")
        zoom_box.append(zoom_out)
        zoom_box.append(self.zoom_label)
        zoom_box.append(zoom_in)
        zoom_box.append(zoom_fit)
        header.pack_end(zoom_box)
        fullscreen = Gtk.ToggleButton(icon_name="view-fullscreen-symbolic",
                                      tooltip_text=_("Full Screen (F11)"), action_name="win.fullscreen")
        header.pack_end(fullscreen)

        self.scroller = _ResizeScrolledWindow(self._on_view_resized,
                                              hscrollbar_policy=Gtk.PolicyType.AUTOMATIC,
                                              vscrollbar_policy=Gtk.PolicyType.AUTOMATIC,
                                              hexpand=True, vexpand=True)
        center = Gtk.Box(halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
        self.picture = Gtk.Picture(content_fit=Gtk.ContentFit.FILL, can_shrink=False)
        center.append(self.picture)
        self.scroller.set_child(center)

        self.crop_layer = Gtk.DrawingArea(hexpand=True, vexpand=True, visible=False)
        self.crop_layer.set_draw_func(self._draw_crop)
        drag = Gtk.GestureDrag()
        drag.connect("drag-begin", self._on_crop_begin)
        drag.connect("drag-update", self._on_crop_update)
        drag.connect("drag-end", self._on_crop_end)
        self.crop_layer.add_controller(drag)
        double = Gtk.GestureClick()
        double.connect("pressed", self._on_crop_double_click)
        self.crop_layer.add_controller(double)
        scroll = Gtk.EventControllerScroll(flags=Gtk.EventControllerScrollFlags.VERTICAL)
        scroll.connect("scroll", self._on_scroll_zoom)
        self.crop_layer.add_controller(scroll)

        self.overlay = Gtk.Overlay()
        self.overlay.set_child(self.scroller)
        self.overlay.add_overlay(self.crop_layer)
        view.add_top_bar(header)
        view.set_content(self.overlay)

        # Bottom editing toolbar (hidden in viewer-only mode)
        self.edit_bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6, halign=Gtk.Align.CENTER,
                                margin_top=6, margin_bottom=6, margin_start=12, margin_end=12)
        crop_group = Gtk.Box(css_classes=["linked"])
        self.crop_button = Gtk.ToggleButton(icon_name="object-select-symbolic",
                                            tooltip_text=_("Crop (C) — drag a rectangle on the image"),
                                            action_name="win.crop")
        self.apply_crop_button = Gtk.Button(label=_("Apply"), sensitive=False,
                                            tooltip_text=_("Apply the crop selection (double-click)"),
                                            action_name="win.apply-crop")
        crop_group.append(self.crop_button)
        crop_group.append(self.apply_crop_button)
        self.edit_bar.append(crop_group)
        turn_group = Gtk.Box(css_classes=["linked"])
        for icon, tip, action in (("object-rotate-left-symbolic", _("Rotate Counterclockwise"), "win.rotate-left"),
                                  ("object-rotate-right-symbolic", _("Rotate Clockwise"), "win.rotate-right")):
            button = Gtk.Button(icon_name=icon, tooltip_text=tip, action_name=action)
            turn_group.append(button)
        flip_h = Gtk.Button(label="⇆", tooltip_text=_("Flip Horizontally"), action_name="win.flip-h")
        flip_v = Gtk.Button(label="⇅", tooltip_text=_("Flip Vertically"), action_name="win.flip-v")
        turn_group.append(flip_h)
        turn_group.append(flip_v)
        self.edit_bar.append(turn_group)
        self.edit_bar.append(Gtk.Button(label=_("Resize…"), action_name="win.resize",
                                        tooltip_text=_("Resize the image")))
        self.edit_bar.append(Gtk.Button(icon_name="document-revert-symbolic", action_name="win.revert",
                                        tooltip_text=_("Discard All Changes")))
        save_group = Gtk.Box(css_classes=["linked"])
        save = Gtk.Button(icon_name="document-save-symbolic", action_name="win.save",
                          tooltip_text=_("Save (Ctrl+S) — overwrite the original file"))
        save_as = Gtk.Button(icon_name="document-save-as-symbolic", action_name="win.save-as",
                             tooltip_text=_("Save a Copy As… (Ctrl+Shift+S)"))
        save_group.append(save)
        save_group.append(save_as)
        self.edit_bar.append(save_group)
        view.add_bottom_bar(self.edit_bar)

        self.toast_overlay.set_child(view)
        self.set_content(self.toast_overlay)

    def _setup_actions(self):
        simple = {
            "prev": self._go_prev,
            "next": self._go_next,
            "zoom-in": lambda: self._zoom_by(1.25),
            "zoom-out": lambda: self._zoom_by(0.8),
            "zoom-fit": lambda: self._zoom_fit(),
            "crop": lambda: self._set_crop_mode(not self.crop_mode),
            "apply-crop": self._apply_crop,
            "rotate-left": lambda: self._edit(lambda img: apply_rotate(img, True)),
            "rotate-right": lambda: self._edit(lambda img: apply_rotate(img, False)),
            "flip-h": lambda: self._edit(lambda img: apply_flip(img, True)),
            "flip-v": lambda: self._edit(lambda img: apply_flip(img, False)),
            "resize": self._resize_dialog,
            "revert": self._revert,
            "save": self._save,
            "save-as": self._save_as,
        }
        for name, callback in simple.items():
            action = Gio.SimpleAction.new(name, None)
            action.connect("activate", lambda _a, _p, cb=callback: cb())
            self.add_action(action)
        fullscreen = Gio.SimpleAction.new_stateful("fullscreen", None, GLib.Variant("b", False))
        fullscreen.connect("change-state", lambda a, v: (a.set_state(v), self._set_fullscreen(v.get_boolean())))
        self.add_action(fullscreen)
        self.lookup_action("apply-crop").set_enabled(False)

    def _setup_shortcuts(self):
        def trigger(spec):
            mods = Gdk.ModifierType(0)
            key = spec
            for name, flag in (("<Ctrl>", Gdk.ModifierType.CONTROL_MASK),
                               ("<Shift>", Gdk.ModifierType.SHIFT_MASK),
                               ("<Alt>", Gdk.ModifierType.ALT_MASK)):
                if name in spec:
                    mods |= flag
                    key = key.replace(name, "")
            return Gtk.KeyvalTrigger.new(Gdk.keyval_from_name(key), mods)

        controller = Gtk.ShortcutController(scope=Gtk.ShortcutScope.LOCAL)
        for spec, action in (("Left", "win.prev"), ("Right", "win.next"), ("plus", "win.zoom-in"),
                             ("minus", "win.zoom-out"), ("0", "win.zoom-fit"), ("f", "win.zoom-fit"),
                             ("F11", "win.fullscreen"), ("c", "win.crop"), ("Escape", "win.escape"),
                             ("<Ctrl>s", "win.save"), ("<Ctrl><Shift>s", "win.save-as")):
            controller.add_shortcut(Gtk.Shortcut.new(trigger(spec), Gtk.NamedAction.new(action)))
        self.add_controller(controller)
        escape = Gio.SimpleAction.new("escape", None)
        escape.connect("activate", lambda _a, _p: self._on_escape())
        self.add_action(escape)

    # ------------------------------------------------------------- loading

    def load_current(self):
        self.path = self.paths[self.index]
        name = os.path.basename(self.path)
        self.editable = is_editable(self.path)
        self.dirty = False
        self._set_crop_mode(False)
        if self.editable:
            try:
                self.image = load_image(self.path)
                self.picture.set_pixbuf(pil_to_pixbuf(self.image))
            except Exception as err:  # noqa: BLE001  unreadable file: fall back to viewer mode
                self._toast(_("Could not edit this image: {error}").format(error=err))
                self.image = None
                self.editable = False
        if not self.editable:
            self.image = None
            try:
                self.picture.set_pixbuf(GdkPixbuf.Pixbuf.new_from_file(self.path))
            except GLib.Error:
                self.picture.set_icon_name("image-x-generic")
        self.edit_bar.set_visible(self.editable)
        self._update_title()
        self._apply_display()
        self.prev_button.set_sensitive(self.index > 0)
        self.next_button.set_sensitive(self.index < len(self.paths) - 1)

    def _update_title(self):
        name = os.path.basename(self.path)
        if self.dirty:
            name += " — " + _("modified")
        self.title_widget.set_title(name)
        if self.image is not None:
            w, h = self.image.size
            self.title_widget.set_subtitle(f"{w} × {h} · {self.index + 1}/{len(self.paths)}")
        else:
            self.title_widget.set_subtitle(f"{self.index + 1}/{len(self.paths)}")
        self.set_title(name)

    # ------------------------------------------------------------- display / zoom

    def _on_view_resized(self, _widget, _allocation):
        if self.fit and not self._in_size_allocate:
            self._apply_display()

    def _apply_display(self):
        if self.image is None:
            return
        self._in_size_allocate = True
        try:
            w, h = self.image.size
            if self.fit:
                vw, vh = max(1, self.scroller.get_width()), max(1, self.scroller.get_height())
                self._z = min(min(vw / w, vh / h), 1.0)
            else:
                self._z = self.zoom
            self.picture.set_size_request(max(1, round(w * self._z)), max(1, round(h * self._z)))
            self.zoom_label.set_text(f"{round(self._z * 100)} %")
            self.crop_layer.queue_draw()
        finally:
            self._in_size_allocate = False

    def _zoom_by(self, factor):
        self.fit = False
        self.zoom = min(8.0, max(0.02, self.zoom * factor))
        self._apply_display()

    def _zoom_fit(self):
        self.fit = True
        self._apply_display()

    def _zoom_100(self):
        self.fit = False
        self.zoom = 1.0
        self._apply_display()

    def _set_fullscreen(self, on):
        if on:
            self.fullscreen()
        else:
            self.unfullscreen()

    def _on_scroll_zoom(self, _controller, _dx, dy):
        state = Gtk.accelerator_get_default_mod_mask()
        mask = Gtk.EventController.get_current_event_state()
        if mask & state & Gdk.ModifierType.CONTROL_MASK:
            self._zoom_by(1.1 if dy < 0 else 1 / 1.1)
            return True
        return False

    # ------------------------------------------------------------- navigation

    def _go_prev(self):
        if self.index > 0:
            self.index -= 1
            self.load_current()

    def _go_next(self):
        if self.index < len(self.paths) - 1:
            self.index += 1
            self.load_current()

    # ------------------------------------------------------------- editing

    def _edit(self, operation):
        """Apply a Pillow operation to the current image and refresh the view."""
        if not self.editable or self.image is None:
            return
        self.image = operation(self.image)
        self.dirty = True
        self._set_crop_mode(False)
        self.picture.set_pixbuf(pil_to_pixbuf(self.image))
        self._update_title()
        self._apply_display()

    def _set_crop_mode(self, on):
        if not self.editable:
            on = False
        self.crop_mode = on
        self.crop_start = self.crop_now = None
        self.crop_layer.set_visible(on)
        self.crop_button.set_active(on)
        self.apply_crop_button.set_sensitive(False)
        if on:
            self._toast(_("Drag a rectangle on the image, then Apply (or double-click)"))

    def _crop_box_widget(self):
        """Current crop selection in crop-layer coordinates (may be inverted)."""
        if not self.crop_start or not self.crop_now:
            return None
        x1, y1 = self.crop_start
        x2, y2 = self.crop_now
        return min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)

    def _on_crop_begin(self, gesture, x, y):
        if not self.crop_mode:
            return
        self.crop_start = (x, y)
        self.crop_now = (x, y)
        gesture.set_state(Gtk.EventSequenceState.CLAIMED)

    def _on_crop_update(self, gesture, offset_x, offset_y):
        if not self.crop_mode or not self.crop_start:
            return
        self.crop_now = (self.crop_start[0] + offset_x, self.crop_start[1] + offset_y)
        box = self._crop_box_widget()
        self.apply_crop_button.set_sensitive(box is not None and (box[2] - box[0]) > 4 and (box[3] - box[1]) > 4)
        self.crop_layer.queue_draw()

    def _on_crop_end(self, _gesture, _offset_x, _offset_y):
        if self.crop_mode:
            self.crop_layer.queue_draw()

    def _on_crop_double_click(self, _gesture, n_press, _x, _y):
        if n_press == 2 and self.crop_mode and self._crop_box_widget():
            self._apply_crop()

    def _draw_crop(self, _area, cr, _width, _height):
        box = self._crop_box_widget()
        if not box:
            return
        x, y, w, h = box[0], box[1], box[2] - box[0], box[3] - box[1]
        cr.set_source_rgba(0.25, 0.55, 1.0, 0.25)
        cr.rectangle(x, y, w, h)
        cr.fill()
        cr.set_source_rgba(0.25, 0.55, 1.0, 0.9)
        cr.set_line_width(1.5)
        cr.rectangle(x, y, w, h)
        cr.stroke()

    def _apply_crop(self):
        box = self._crop_box_widget()
        if not box or self.image is None:
            return
        hadj = self.scroller.get_hadjustment().get_value()
        vadj = self.scroller.get_vadjustment().get_value()
        scale = self.image.size[0] / max(1, round(self.image.size[0] * self._z))
        x1 = int((box[0] + hadj) * scale)
        y1 = int((box[1] + vadj) * scale)
        x2 = int((box[2] + hadj) * scale)
        y2 = int((box[3] + vadj) * scale)
        w, h = self.image.size
        x1, x2 = sorted((min(max(x1, 0), w), min(max(x2, 0), w)))
        y1, y2 = sorted((min(max(y1, 0), h), min(max(y2, 0), h)))
        if x2 - x1 < MIN_CROP or y2 - y1 < MIN_CROP:
            self._toast(_("Crop area too small"))
            return
        self._edit(lambda img: apply_crop(img, (x1, y1, x2, y2)))
        self._toast(_("Cropped to {w} × {h}").format(w=x2 - x1, h=y2 - y1))

    def _resize_dialog(self):
        if not self.editable or self.image is None:
            return
        w, h = self.image.size
        dialog = Adw.AlertDialog(heading=_("Resize Image"),
                                 body=_("New size in pixels. The aspect ratio is kept by default."))
        width_row = Adw.SpinRow.new_with_range(1, 30000, 1)
        width_row.set_value(w)
        width_row.set_title(_("Width"))
        height_row = Adw.SpinRow.new_with_range(1, 30000, 1)
        height_row.set_value(h)
        height_row.set_title(_("Height"))
        keep = Gtk.CheckButton(label=_("Keep Aspect Ratio"), active=True, margin_top=8)

        def on_width(_row):
            if keep.get_active():
                height_row.set_value(max(1, round(h * width_row.get_value() / w)))

        def on_height(_row):
            if keep.get_active():
                width_row.set_value(max(1, round(w * height_row.get_value() / h)))

        width_row.connect("notify::value", on_width)
        height_row.connect("notify::value", on_height)
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        box.append(width_row)
        box.append(height_row)
        box.append(keep)
        dialog.set_extra_child(box)
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("apply", _("Resize"))
        dialog.set_response_appearance("apply", Adw.ResponseAppearance.SUGGESTED)
        dialog.set_default_response("apply")
        dialog.set_close_response("cancel")

        def on_response(_d, response):
            if response != "apply":
                return
            size = (int(width_row.get_value()), int(height_row.get_value()))
            self._edit(lambda img: apply_resize(img, size))
            self._toast(_("Resized to {w} × {h}").format(w=size[0], h=size[1]))

        dialog.connect("response", on_response)
        dialog.present(self)

    def _revert(self):
        if not self.dirty:
            return
        dialog = Adw.AlertDialog(heading=_("Discard Changes?"),
                                 body=_("The image will be reloaded from disk; unsaved edits are lost."))
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("discard", _("Discard"))
        dialog.set_response_appearance("discard", Adw.ResponseAppearance.DESTRUCTIVE)
        dialog.set_close_response("cancel")
        dialog.connect("response", lambda _d, r: self.load_current() if r == "discard" else None)
        dialog.present(self)

    # ------------------------------------------------------------- saving

    def _save(self):
        if not self.editable or self.image is None:
            return
        if not self.dirty:
            self._toast(_("No changes to save"))
            return
        try:
            save_image(self.image, self.path)
        except (OSError, ValueError) as err:
            self._toast(_("Could not save: {error}").format(error=err.strerror or err))
            return
        self.dirty = False
        self._update_title()
        self._toast(_("Image saved"))
        pane = getattr(self.galet_window, "current_pane", None)
        if pane is not None:
            GLib.idle_add(pane.reload)  # refresh the thumbnail in the file list

    def _save_as(self):
        if not self.editable or self.image is None:
            return
        dialog = Gtk.FileDialog(title=_("Save a Copy As…"))
        base, ext = os.path.splitext(os.path.basename(self.path))
        dialog.set_initial_name(base + "-copy" + (ext or ".png"))
        filters = Gio.ListStore.new(Gtk.FileFilter)
        for label, mime, pattern in ((_("PNG image"), "image/png", "*.png"),
                                     (_("JPEG image"), "image/jpeg", "*.jpg"),
                                     (_("WebP image"), "image/webp", "*.webp")):
            file_filter = Gtk.FileFilter(name=label)
            file_filter.add_mime_type(mime)
            file_filter.add_pattern(pattern)
            filters.append(file_filter)
        dialog.set_filters(filters)
        dialog.save(self, None, self._on_save_as)

    def _on_save_as(self, dialog, result):
        try:
            gfile = dialog.save_finish(result)
        except GLib.Error:
            return  # cancelled
        path = gfile.get_path()
        if not path:
            self._toast(_("Only local files are supported"))
            return
        if os.path.splitext(path)[1].lower() not in SAVE_FORMATS:
            path += ".png"
        try:
            save_image(self.image, path)
        except (OSError, ValueError) as err:
            self._toast(_("Could not save: {error}").format(error=err.strerror or err))
            return
        self.paths[self.index] = path
        self.path = path
        self.dirty = False
        self._update_title()
        self._toast(_("Saved as {name}").format(name=os.path.basename(path)))

    # ------------------------------------------------------------- close

    def _on_escape(self):
        if self.crop_mode:
            self._set_crop_mode(False)
        else:
            self.close()

    def _on_close_request(self, _window):
        if not self.dirty:
            return False
        dialog = Adw.AlertDialog(heading=_("Save Changes?"),
                                 body=_("“{name}” has unsaved edits.").format(name=os.path.basename(self.path)))
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("discard", _("Don't Save"))
        dialog.add_response("save", _("Save"))
        dialog.set_response_appearance("save", Adw.ResponseAppearance.SUGGESTED)
        dialog.set_response_appearance("discard", Adw.ResponseAppearance.DESTRUCTIVE)
        dialog.set_default_response("save")
        dialog.set_close_response("cancel")

        def on_response(_d, response):
            if response == "save":
                self._save()
            if response in ("save", "discard"):
                self.dirty = False
                self.destroy()

        dialog.connect("response", on_response)
        dialog.present(self)
        return True  # closing is handled by the dialog

    def _toast(self, message):
        self.toast_overlay.add_toast(Adw.Toast(title=GLib.markup_escape_text(message)))


def open_editor(galet_window, item):
    """Open the viewer/editor for a selected file (context menu, double-click)."""
    path = item.path or item.target_file.get_path()
    if not path:
        galet_window.toast(_("This image is not on the local file system"))
        return
    ImageWindow(galet_window.app, galet_window, path).present()
