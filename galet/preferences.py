"""Settings window, organised like Finder's: General, Sidebar, Tags, Advanced."""

from gi.repository import Adw, Gdk, Gio, GLib, Gtk, Pango

from . import servers
from .i18n import _
from .tags import PALETTE
from .widgets import TagDots

START_CHOICES = (("home", "Home"), ("recent", "Recent"), ("desktop", "Desktop"),
                 ("documents", "Documents"), ("downloads", "Downloads"))
VIEW_CHOICES = (("grid", "Icons"), ("list", "List"), ("columns", "Columns"), ("gallery", "Gallery"))
SIDEBAR_CHOICES = (
    ("recent", "Recent"), ("home", "Home"), ("desktop", "Desktop"), ("documents", "Documents"),
    ("downloads", "Downloads"), ("pictures", "Pictures"), ("music", "Music"), ("videos", "Videos"),
    ("bookmarks", "Bookmarks"), ("computer", "Computer"), ("mounts", "External Drives"),
    ("network", "Network"), ("servers", "Servers"), ("trash", "Trash"), ("tags", "Tags"),
)


def _switch(settings, key, title, subtitle=None):
    row = Adw.SwitchRow(title=title, active=bool(settings.get(key)))
    if subtitle:
        row.set_subtitle(subtitle)
    row.connect("notify::active", lambda r, _p: settings.set(key, r.get_active()))
    return row


def _hex(rgba):
    return "#" + "".join(f"{round(c * 255):02x}" for c in (rgba.red, rgba.green, rgba.blue))


def _combo(settings, key, title, choices, default=None):
    row = Adw.ComboRow(title=title, model=Gtk.StringList.new([_(label) for _k, label in choices]))
    keys = [k for k, _label in choices]
    current = settings.get(key, default)
    if current in keys:
        row.set_selected(keys.index(current))
    row.connect("notify::selected", lambda r, _p: settings.set(key, keys[r.get_selected()]))
    return row


def _color_dropdown(color):
    dropdown = Gtk.DropDown.new_from_strings([_("No Color")] + [_(name) for name, _c in PALETTE])
    dropdown.set_valign(Gtk.Align.CENTER)
    colors = [None] + [c for _n, c in PALETTE]
    dropdown.set_selected(colors.index(color) if color in colors else 0)
    return dropdown, colors


class PreferencesDialog(Adw.PreferencesDialog):
    def __init__(self, app):
        super().__init__(title=_("Settings"), search_enabled=False, content_width=700, content_height=620)
        self.settings = app.settings
        self.tagstore = app.tagstore
        self._theme_previews = []
        self.add(self._appearance_page())
        self.add(self._general_page())
        self.add(self._sidebar_page())
        self.add(self._folders_page())
        self.add(self._tags_page())
        self.add(self._servers_page())
        self.add(self._ai_page())
        self.add(self._advanced_page())
        from .help import help_page

        self.help_page = help_page(app.get_active_window)
        self.add(self.help_page)
        self._tags_handler = self.tagstore.connect("tags-changed", lambda *_a: self._fill_tags())
        self._settings_handler = self.settings.connect("changed", self._on_setting_changed)
        self._dark_handler = Adw.StyleManager.get_default().connect("notify::dark",
                                                                    lambda *_a: self._redraw_theme_previews())
        self.connect("closed", self._on_closed)
        self.app = app

    def _on_setting_changed(self, _settings, key):
        if key == "servers":
            self._fill_servers()
        elif key == "folder_palette":
            self._fill_folder_palette()
        elif key in ("color_scheme", "window_buttons", "window_controls", "theme"):
            self._redraw_theme_previews()

    def _redraw_theme_previews(self):
        for area in self._theme_previews:
            area.queue_draw()

    def _on_closed(self, *_args):
        self.tagstore.disconnect(self._tags_handler)
        self.settings.disconnect(self._settings_handler)
        Adw.StyleManager.get_default().disconnect(self._dark_handler)

    # ------------------------------------------------------------- appearance

    def _appearance_page(self):
        from . import themes

        page = Adw.PreferencesPage(title=_("Appearance"), icon_name="applications-graphics-symbolic")
        group = Adw.PreferencesGroup(title=_("Theme"),
                                     description=_("Change the look of Galet: colours, window buttons, font."))
        cards = Gtk.FlowBox(selection_mode=Gtk.SelectionMode.NONE, max_children_per_line=4, min_children_per_line=2,
                            homogeneous=True, column_spacing=12, row_spacing=12, margin_top=6)
        first = None
        self.theme_buttons = {}
        style_manager = Adw.StyleManager.get_default()

        def draw_card(_area, cr, w, h, theme_name):
            forced = self.settings.get("color_scheme", "auto")
            is_dark = forced == "dark" if forced in ("light", "dark") else style_manager.get_dark()
            themes.draw_preview(
                cr, w, h, theme_name, is_dark,
                buttons_override=self.settings.get("window_buttons", "theme"),
                controls_override=self.settings.get("window_controls", "theme"),
            )

        for name in themes.THEME_ORDER:
            preview = Gtk.DrawingArea(content_width=120, content_height=78)
            preview.set_draw_func(draw_card, name)
            self._theme_previews.append(preview)
            box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
            box.append(preview)
            box.append(Gtk.Label(label=_(themes.THEMES[name]["label"])))
            button = Gtk.ToggleButton(child=box, group=first, css_classes=["flat", "galet-theme-card"])
            first = first or button
            button.set_active(self.settings.get("theme", "system") == name)
            button.connect("toggled", lambda b, n=name: b.get_active() and self._set_theme(n))
            cards.append(button)
            self.theme_buttons[name] = button
        group.add(cards)
        page.add(group)

        style = Adw.PreferencesGroup()
        style.add(_combo(self.settings, "color_scheme", _("Style"), themes.COLOR_SCHEMES, default="auto"))
        style.add(_combo(self.settings, "window_buttons", _("Window buttons style"),
                         themes.BUTTON_STYLES, default="theme"))
        style.add(_combo(self.settings, "window_controls", _("Window buttons position"),
                         themes.CONTROL_SIDES, default="theme"))
        page.add(style)

        self.custom_group = Adw.PreferencesGroup(title=_("Custom Theme"))
        accent = Adw.ActionRow(title=_("Accent colour"))
        color_button = Gtk.ColorDialogButton(dialog=Gtk.ColorDialog(with_alpha=False), valign=Gtk.Align.CENTER)
        rgba = Gdk.RGBA()
        rgba.parse(self.settings.get("custom_accent", themes.CUSTOM_DEFAULTS["custom_accent"]))
        color_button.set_rgba(rgba)
        color_button.connect("notify::rgba", lambda b, _p: self.settings.set("custom_accent", _hex(b.get_rgba())))
        accent.add_suffix(color_button)
        self.custom_group.add(accent)
        radius = Adw.ActionRow(title=_("Rounded corners"))
        scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 16, 1)
        scale.set_value(self.settings.get("custom_radius", themes.CUSTOM_DEFAULTS["custom_radius"]))
        scale.set_size_request(180, -1)
        scale.set_draw_value(False)
        scale.set_valign(Gtk.Align.CENTER)
        scale.connect("value-changed", lambda sc: self.settings.set("custom_radius", int(sc.get_value())))
        radius.add_suffix(scale)
        self.custom_group.add(radius)
        font_row = Adw.ActionRow(title=_("Font"))
        font_button = Gtk.FontDialogButton(dialog=Gtk.FontDialog(), level=Gtk.FontLevel.FAMILY,
                                           valign=Gtk.Align.CENTER)
        current_font = self.settings.get("custom_font", "")
        if current_font:
            font_button.set_font_desc(Pango.FontDescription.from_string(current_font))
        font_button.connect("notify::font-desc",
                            lambda b, _p: self.settings.set("custom_font", b.get_font_desc().get_family() or ""))
        font_row.add_suffix(font_button)
        self.custom_group.add(font_row)
        tint = Adw.SwitchRow(title=_("Tint the sidebar with the accent colour"),
                             active=bool(self.settings.get("custom_sidebar_tint",
                                                           themes.CUSTOM_DEFAULTS["custom_sidebar_tint"])))
        tint.connect("notify::active", lambda r, _p: self.settings.set("custom_sidebar_tint", r.get_active()))
        self.custom_group.add(tint)
        self.custom_group.set_visible(self.settings.get("theme") == "custom")
        page.add(self.custom_group)
        return page

    def _set_theme(self, name):
        self.settings.set("theme", name)
        self.custom_group.set_visible(name == "custom")

    # ---------------------------------------------------------------- general

    def _general_page(self):
        page = Adw.PreferencesPage(title=_("General"), icon_name="preferences-system-symbolic")

        windows = Adw.PreferencesGroup(title=_("Windows"))
        windows.add(_combo(self.settings, "new_window_location", _("New windows show"), START_CHOICES))
        windows.add(_switch(self.settings, "open_in_tabs", _("Open folders in tabs instead of new windows"),
                            _("When another application asks to open a folder")))
        page.add(windows)

        search_group = Adw.PreferencesGroup(title=_("Search"))
        search_group.add(_combo(self.settings, "search_style", _("Search window (Ctrl+F)"),
                                (("spotlight", "Big search bar (Spotlight style)"),
                                 ("classic", "Bar inside the window, with filters"))))
        search_group.add(_combo(self.settings, "search_default_mode", _("Default search mode"),
                                (("simple", "Simple (file and folder names)"),
                                 ("ai", "AI (plain-language sentences)"))))
        page.add(search_group)

        view = Adw.PreferencesGroup(title=_("View"))
        view.add(_combo(self.settings, "view_mode", _("Default view"), VIEW_CHOICES))

        size_row = Adw.ActionRow(title=_("Icon size"))
        scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 32, 128, 16)
        scale.set_value(self.settings.get("icon_size"))
        scale.set_size_request(200, -1)
        scale.set_valign(Gtk.Align.CENTER)
        scale.set_draw_value(False)
        for mark in (32, 64, 96, 128):
            scale.add_mark(mark, Gtk.PositionType.BOTTOM, None)
        scale.connect("value-changed", lambda s: self.settings.set("icon_size", int(round(s.get_value() / 16) * 16)))
        size_row.add_suffix(scale)
        view.add(size_row)
        view.add(_switch(self.settings, "show_bottom_bar", _("Show path and status bar")))
        page.add(view)

        updates = Adw.PreferencesGroup(title=_("Updates"))
        updates.add(_switch(self.settings, "check_updates", _("Check for updates at startup"),
                            _("Once a day; a notification offers the download when a new version exists.")))
        page.add(updates)
        return page

    # ---------------------------------------------------------------- sidebar

    def _sidebar_page(self):
        page = Adw.PreferencesPage(title=_("Sidebar"), icon_name="sidebar-show-symbolic")
        group = Adw.PreferencesGroup(title=_("Show these items in the sidebar"))
        for key, label in SIDEBAR_CHOICES:
            row = Adw.SwitchRow(title=_(label), active=self.settings.sidebar_shows(key))
            row.connect("notify::active", lambda r, _p, k=key: self.settings.set_sidebar(k, r.get_active()))
            group.add(row)
        page.add(group)
        return page

    # ---------------------------------------------------------------- folders

    def _folders_page(self):
        from . import folders

        page = Adw.PreferencesPage(title=_("Folders"), icon_name="folder-symbolic")
        self.folders_page = page
        look = Adw.PreferencesGroup(title=_("Folder Colours"),
                                    description=_("Right-click a folder → Folder Colour to colour it."))
        look.add(_switch(self.settings, "folder_color_from_tags", _("Colour folders with their tag colour"),
                         _("A folder tagged “Red” shows a red folder icon")))
        choices = [("", _("Theme icon"))] + [(color, _(name)) for name, color in folders.palette(self.settings)]
        default = Adw.ComboRow(title=_("Default colour of all folders"),
                               model=Gtk.StringList.new([label for _c, label in choices]))
        current = self.settings.get("default_folder_color", "")
        values = [c for c, _l in choices]
        default.set_selected(values.index(current) if current in values else 0)
        default.connect("notify::selected", lambda r, _p: self.settings.set("default_folder_color",
                                                                           values[r.get_selected()]))
        look.add(default)
        page.add(look)

        add_group = Adw.PreferencesGroup(title=_("Add a Folder Colour"))
        entry = Adw.EntryRow(title=_("Name"), show_apply_button=True)
        color_button = Gtk.ColorDialogButton(dialog=Gtk.ColorDialog(with_alpha=False), valign=Gtk.Align.CENTER)
        rgba = Gdk.RGBA()
        rgba.parse("#5e81ac")
        color_button.set_rgba(rgba)
        entry.add_suffix(color_button)

        def add(_row):
            name = entry.get_text().strip()
            if not name:
                return
            current_palette = [{"name": n, "color": c} for n, c in folders.palette(self.settings)]
            current_palette.append({"name": name, "color": _hex(color_button.get_rgba())})
            self.settings.set("folder_palette", current_palette)
            entry.set_text("")

        entry.connect("apply", add)
        entry.connect("entry-activated", add)
        add_group.add(entry)
        page.add(add_group)
        self.palette_group = None
        self._fill_folder_palette()
        return page

    def _fill_folder_palette(self):
        from . import folders

        if self.palette_group is not None:
            self.folders_page.remove(self.palette_group)
        group = Adw.PreferencesGroup(title=_("Colours in the Menu"))
        reset = Gtk.Button(label=_("Reset"), css_classes=["flat"], valign=Gtk.Align.CENTER)
        reset.connect("clicked", lambda _b: self.settings.set("folder_palette", []))
        group.set_header_suffix(reset)
        entries = folders.palette(self.settings)
        for index, (name, color) in enumerate(entries):
            row = Adw.ActionRow(title=GLib.markup_escape_text(_(name)), subtitle=color)
            dots = TagDots(self.tagstore, 16)
            dots.set_colors([color])
            row.add_prefix(dots)
            remove = Gtk.Button(icon_name="user-trash-symbolic", css_classes=["flat"], valign=Gtk.Align.CENTER,
                                tooltip_text=_("Remove"))

            def on_remove(_b, i=index):
                kept = [{"name": n, "color": c} for j, (n, c) in enumerate(folders.palette(self.settings)) if j != i]
                self.settings.set("folder_palette", kept or [{"name": n, "color": c} for n, c in folders.PALETTE][:1])

            remove.connect("clicked", on_remove)
            row.add_suffix(remove)
            group.add(row)
        self.palette_group = group
        self.folders_page.add(group)

    # ------------------------------------------------------------------- tags

    def _tags_page(self):
        self.tags_page = Adw.PreferencesPage(title=_("Tags"), icon_name="galet-tag-symbolic")
        self.tags_group = None

        new_group = Adw.PreferencesGroup(title=_("New Tag"))
        entry = Adw.EntryRow(title=_("Name"), show_apply_button=True)
        dropdown, colors = _color_dropdown("#007aff")
        entry.add_suffix(dropdown)

        def create(_row):
            if entry.get_text().strip():
                self.tagstore.add_tag(entry.get_text(), colors[dropdown.get_selected()])
                entry.set_text("")

        entry.connect("apply", create)
        entry.connect("entry-activated", create)
        new_group.add(entry)
        self.tags_page.add(new_group)
        self._fill_tags()
        return self.tags_page

    def _fill_tags(self):
        if self.tags_group is not None:
            self.tags_page.remove(self.tags_group)
        self.tags_group = Adw.PreferencesGroup(
            title=_("Your Tags"),
            description=_("Rename a tag by editing its name. The switch shows it in the sidebar."))
        for tag in self.tagstore.tags:
            self.tags_group.add(self._tag_row(tag))
        self.tags_page.add(self.tags_group)

    def _tag_row(self, tag):
        name = tag["name"]
        row = Adw.EntryRow(title=_("Tag"), text=name, show_apply_button=True)
        dots = TagDots(self.tagstore, 14)
        dots.set_colors([tag["color"]])
        row.add_prefix(dots)

        dropdown, colors = _color_dropdown(tag["color"])
        dropdown.connect("notify::selected",
                         lambda d, _p: self.tagstore.set_color(name, colors[d.get_selected()]))
        row.add_suffix(dropdown)

        visible = Gtk.Switch(active=tag.get("visible", True), valign=Gtk.Align.CENTER,
                             tooltip_text=_("Show in sidebar"))
        visible.connect("notify::active", lambda s, _p: self.tagstore.set_visible(name, s.get_active()))
        row.add_suffix(visible)

        delete = Gtk.Button(icon_name="user-trash-symbolic", valign=Gtk.Align.CENTER,
                            css_classes=["flat"], tooltip_text=_("Delete Tag…"))
        delete.connect("clicked", lambda _b: self._confirm_delete(name))
        row.add_suffix(delete)

        def rename(r):
            if not self.tagstore.rename_tag(name, r.get_text()):
                r.set_text(name)
                self.add_toast(Adw.Toast(title=_("This name is already used.")))

        row.connect("apply", rename)
        return row

    def _confirm_delete(self, name):
        dialog = Adw.AlertDialog(heading=_("Delete Tag “{name}”?").format(name=name),
                                 body=_("The tag will be removed from all files."))
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("delete", _("Delete"))
        dialog.set_response_appearance("delete", Adw.ResponseAppearance.DESTRUCTIVE)
        dialog.set_close_response("cancel")
        dialog.connect("response", lambda _d, r: self.tagstore.remove_tag(name) if r == "delete" else None)
        dialog.present(self)

    # ---------------------------------------------------------------- servers

    def _servers_page(self):
        self.servers_page = Adw.PreferencesPage(title=_("Servers"), icon_name="network-server-symbolic")
        self.servers_group = None
        self._fill_servers()
        return self.servers_page

    def _fill_servers(self):
        if self.servers_group is not None:
            self.servers_page.remove(self.servers_group)
        group = Adw.PreferencesGroup(
            title=_("My Servers"),
            description=_("Shown in the sidebar. Passwords are kept in the system keyring (GNOME Keyring / KWallet)."))
        add = Gtk.Button(icon_name="list-add-symbolic", css_classes=["flat"], tooltip_text=_("New Server"))
        add.connect("clicked", lambda *_a: servers.ServerEditor(self.app.get_active_window()).present(self))
        group.set_header_suffix(add)
        for server in servers.saved_servers(self.settings):
            row = Adw.ActionRow(title=GLib.markup_escape_text(server["name"]),
                                subtitle=GLib.markup_escape_text(servers.describe(server)), activatable=True)
            row.add_prefix(Gtk.Image(icon_name=servers.protocol_info(server["protocol"])[3]))
            row.add_suffix(Gtk.Image(icon_name="document-edit-symbolic"))
            row.connect("activated", lambda _r, s=server: servers.ServerEditor(
                self.app.get_active_window(), s).present(self))
            group.add(row)
        self.servers_group = group
        self.servers_page.add(group)
        self._fill_security()

    def _fill_security(self):
        from . import vault as vault_module

        if getattr(self, "security_group", None) is not None:
            self.servers_page.remove(self.security_group)
        vault = vault_module.get(self.settings)
        if vault.plain:
            status = _("Not encrypted: the system keyring (GNOME Keyring / KWallet) is not available.")
        elif vault.uses_master:
            status = _("Encrypted (AES-256), locked by your master password.")
        else:
            status = _("Encrypted (AES-256) with a key kept in the system keyring (GNOME Keyring / KWallet).")
        group = Adw.PreferencesGroup(title=_("Security"))
        row = Adw.ActionRow(title=_("Server List"), subtitle=status)
        row.add_prefix(Gtk.Image(icon_name="security-high-symbolic"))
        group.add(row)
        master = Adw.ActionRow(title=_("Master Password"),
                               subtitle=_("Lock the server list like a vault: asked once per session."),
                               activatable=not vault.locked and not vault.plain)
        master.add_suffix(Gtk.Label(label=_("On") if vault.uses_master else _("Off"), css_classes=["dim-label"]))
        master.add_suffix(Gtk.Image(icon_name="go-next-symbolic"))
        master.connect("activated", lambda *_a: servers.master_password_dialog(self, self.settings,
                                                                               self._fill_security))
        group.add(master)
        if vault.uses_master and not vault.locked:
            lock = Gtk.Button(label=_("Lock Servers"), valign=Gtk.Align.CENTER, css_classes=["flat"])
            lock.connect("clicked", lambda *_a: vault.lock())
            row.add_suffix(lock)
        self.security_group = group
        self.servers_page.add(group)

    # --------------------------------------------------------------------- AI

    def _ai_page(self):
        from . import ai

        page = Adw.PreferencesPage(title=_("AI"), icon_name="galet-ai-symbolic")
        self.ai_page = page
        intro = Adw.PreferencesGroup(
            title=_("AI (optional)"),
            description=_("Search in plain language and get tag suggestions. With Ollama everything stays on "
                          "your computer; online services receive file names and short document excerpts."))
        intro.add(_switch(self.settings, "ai_enabled", _("Enable AI features")))
        names = list(ai.PROVIDER_ORDER)
        self.provider_row = Adw.ComboRow(title=_("Provider"),
                                         model=Gtk.StringList.new([_(ai.PROVIDERS[n]["label"]) for n in names]))
        self.provider_row.set_selected(names.index(ai.provider(self.settings)))
        self.provider_row.connect("notify::selected", lambda r, _p: self._on_provider(names[r.get_selected()]))
        intro.add(self.provider_row)
        from .photoindex import PHOTO_INDEX

        photos = Adw.ActionRow(title=_("Analysed photos"),
                               subtitle=_("{n} photos described by the AI, stored only on this computer").format(
                                   n=PHOTO_INDEX.count()))
        forget = Gtk.Button(label=_("Forget"), css_classes=["flat"], valign=Gtk.Align.CENTER)
        forget.connect("clicked", lambda _b: (PHOTO_INDEX.clear(), photos.set_subtitle(
            _("{n} photos described by the AI, stored only on this computer").format(n=0))))
        photos.add_suffix(forget)
        intro.add(photos)
        page.add(intro)
        self.ai_group = None
        self._fill_ai_provider()
        return page

    def _on_provider(self, name):
        from . import ai

        if name == ai.provider(self.settings):
            return
        accepted = self.settings.get("ai_cloud_ok", []) or []
        if ai.is_cloud(name) and name not in accepted:
            dialog = Adw.AlertDialog(
                heading=_("Send data to {service}?").format(service=_(ai.PROVIDERS[name]["label"])),
                body=_("When you use AI features, Galet will send file names and short excerpts of the selected "
                       "documents to this online service. Nothing is sent until you use an AI feature."))
            dialog.add_response("cancel", _("Cancel"))
            dialog.add_response("ok", _("I Agree"))
            dialog.set_response_appearance("ok", Adw.ResponseAppearance.SUGGESTED)
            dialog.set_close_response("cancel")

            def on_response(_d, response):
                if response == "ok":
                    self.settings.set("ai_cloud_ok", accepted + [name])
                    self.settings.set("ai_provider", name)
                    self._fill_ai_provider()
                else:
                    names = list(ai.PROVIDER_ORDER)
                    self.provider_row.set_selected(names.index(ai.provider(self.settings)))

            dialog.connect("response", on_response)
            dialog.present(self)
            return
        self.settings.set("ai_provider", name)
        self._fill_ai_provider()

    def _fill_ai_provider(self):
        from . import ai

        if self.ai_group is not None:
            for group in self.ai_group:
                self.ai_page.remove(group)
        name = ai.provider(self.settings)
        info = ai.PROVIDERS[name]
        groups = []
        group = Adw.PreferencesGroup(title=_(info["label"]))
        groups.append(group)

        if name == "ollama":
            url = Adw.EntryRow(title=_("Ollama address"), text=self.settings.get("ai_url", ai.DEFAULT_OLLAMA_URL),
                               show_apply_button=True)
            url.connect("apply", lambda r: self.settings.set("ai_url", r.get_text().strip() or ai.DEFAULT_OLLAMA_URL))
            group.add(url)
            self._models = [ai.model(self.settings, "ollama")]
            self.model_row = Adw.ComboRow(title=_("Model"), model=Gtk.StringList.new(self._models))
            refresh = Gtk.Button(icon_name="view-refresh-symbolic", css_classes=["flat"], valign=Gtk.Align.CENTER,
                                 tooltip_text=_("Refresh the list of models"))
            refresh.connect("clicked", lambda _b: self._load_models())
            self.model_row.add_suffix(refresh)
            self.model_row.connect("notify::selected", self._on_model_selected)
            group.add(self.model_row)
            install = Adw.PreferencesGroup(title=_("Install Ollama"),
                                           description=_("In a terminal: install Ollama, then download a model."))
            for command in ("curl -fsSL https://ollama.com/install.sh | sh", "ollama pull llama3.2"):
                row = Adw.ActionRow(title=command, title_selectable=True)
                row.add_css_class("monospace")
                install.add(row)
            groups.append(install)
            GLib.idle_add(self._load_models)
        else:
            if info["key"]:
                key = Adw.PasswordEntryRow(title=_("API key"), show_apply_button=True)
                if ai.get_key(name):
                    key.set_text("••••••••••••")

                def save_key(row, n=name):
                    text = row.get_text().strip()
                    if text and set(text) != {"•"}:
                        try:
                            ai.set_key(n, text)
                            self.add_toast(Adw.Toast(title=_("API key saved in the GNOME keyring")))
                        except Exception as err:  # noqa: BLE001
                            self.add_toast(Adw.Toast(title=GLib.markup_escape_text(str(err))))
                        row.set_text("••••••••••••")

                key.connect("apply", save_key)
                if name in ai.KEY_URLS:
                    link = Gtk.LinkButton(uri=ai.KEY_URLS[name], label=_("Get a key"), valign=Gtk.Align.CENTER)
                    key.add_suffix(link)
                group.add(key)
                clear = Adw.ActionRow(title=_("Forget the API key"))
                forget = Gtk.Button(label=_("Forget"), css_classes=["flat"], valign=Gtk.Align.CENTER)
                forget.connect("clicked", lambda _b, n=name: (ai.set_key(n, ""), self._fill_ai_provider()))
                clear.add_suffix(forget)
                group.add(clear)
            if info["model"]:
                model_row = Adw.EntryRow(title=_("Model"), text=ai.model(self.settings, name), show_apply_button=True)
                model_row.connect("apply", lambda r, n=name: ai.set_model(self.settings, n, r.get_text()))
                group.add(model_row)
            if name == "claude":
                try:
                    import anthropic  # noqa: F401
                except ImportError:
                    row = Adw.ActionRow(title=_("Requires the “anthropic” Python package"),
                                        subtitle="pip install --user anthropic", subtitle_selectable=True)
                    row.add_prefix(Gtk.Image(icon_name="dialog-warning-symbolic"))
                    group.add(row)
            if name in ("claude-cli", "gemini-cli"):
                program = "claude" if name == "claude-cli" else "gemini"
                found = ai.cli_available(name)
                status = Adw.ActionRow(
                    title=_("“{program}” is installed").format(program=program) if found
                    else _("“{program}” is not installed").format(program=program),
                    subtitle=_("Uses your existing subscription: no API key needed.") if found else
                    ("npm install -g @anthropic-ai/claude-code" if program == "claude"
                     else "npm install -g @google/gemini-cli"),
                    subtitle_selectable=True)
                status.add_prefix(Gtk.Image(icon_name="emblem-ok-symbolic" if found else "dialog-warning-symbolic"))
                group.add(status)
            privacy = Adw.PreferencesGroup(description=_(
                "Privacy: file names and short excerpts of the documents you select are sent to this service "
                "only when you use an AI feature."))
            groups.append(privacy)

        for g in groups:
            self.ai_page.add(g)
        self.ai_group = groups

    def _load_models(self):
        from . import ai

        def done(names, error):
            if error or not names or getattr(self, "model_row", None) is None:
                return
            self._models = names
            self.model_row.set_model(Gtk.StringList.new(names))
            current = ai.model(self.settings, "ollama")
            if current in names:
                self.model_row.set_selected(names.index(current))

        ai.run(lambda: ai.ollama_models(self.settings), done)
        return GLib.SOURCE_REMOVE

    def _on_model_selected(self, row, _pspec):
        from . import ai

        index = row.get_selected()
        if 0 <= index < len(self._models):
            ai.set_model(self.settings, "ollama", self._models[index])

    # --------------------------------------------------------------- advanced

    # ----------------------------------------------------------------- backup

    def _backup_group(self):
        from . import backup

        group = Adw.PreferencesGroup(
            title=_("Backup"),
            description=_("Save your settings, tags, folder colours, favourites and servers in a file, to "
                          "restore them later or on another computer. API keys and passwords are not included."))
        labels = {"settings": _("Settings (theme, sidebar, view modes…)"),
                  "tags": _("Tag names and colours"),
                  "file_tags": _("Tags of your files and folders"), "folder_colors": _("Folder colours"),
                  "bookmarks": _("Sidebar favourites"), "photo_descriptions": _("AI photo descriptions"),
                  "servers": _("Servers and recent addresses (without passwords)"),
                  "mounts": _("Mounted drives and external volumes")}
        expander = Adw.ExpanderRow(title=_("What to include"), subtitle=_("Everything, by default"))
        self.backup_rows = {}
        for key in backup.SECTIONS:
            row = Adw.SwitchRow(title=labels[key], active=True)
            expander.add_row(row)
            self.backup_rows[key] = row
        group.add(expander)
        self.backup_encrypt = Adw.SwitchRow(title=_("Encrypt the backup"), active=True,
                                            subtitle=_("Protected by a password you choose (AES-256)"))
        group.add(self.backup_encrypt)
        actions = Adw.ActionRow(title=_("Backup file"))
        export = Gtk.Button(label=_("Export…"), valign=Gtk.Align.CENTER, css_classes=["suggested-action"])
        export.connect("clicked", lambda _b: self._export_backup())
        restore = Gtk.Button(label=_("Import…"), valign=Gtk.Align.CENTER)
        restore.connect("clicked", lambda _b: self._import_backup())
        actions.add_suffix(restore)
        actions.add_suffix(export)
        group.add(actions)
        return group

    def _backup_sections(self):
        return tuple(key for key, row in self.backup_rows.items() if row.get_active())

    def _toast(self, text):
        self.add_toast(Adw.Toast(title=GLib.markup_escape_text(text), timeout=4))

    def _ask_backup_password(self, confirm, callback, heading=None, body=None):
        dialog = Adw.AlertDialog(heading=heading or _("Backup Password"), body=body or "")
        group = Adw.PreferencesGroup()
        first = Adw.PasswordEntryRow(title=_("Password"))
        group.add(first)
        second = Adw.PasswordEntryRow(title=_("Confirm"))
        if confirm:
            group.add(second)
        dialog.set_extra_child(group)
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("ok", _("Continue"))
        dialog.set_response_appearance("ok", Adw.ResponseAppearance.SUGGESTED)
        dialog.set_response_enabled("ok", False)
        dialog.set_close_response("cancel")

        def valid():
            return bool(first.get_text()) and (not confirm or (len(first.get_text()) >= 6
                                                               and first.get_text() == second.get_text()))

        for row in (first, second):
            row.connect("changed", lambda *_a: dialog.set_response_enabled("ok", valid()))

        answered = []

        def respond(_d, response):
            if answered:
                return
            answered.append(response)
            if response == "ok" and valid():
                callback(first.get_text())

        def submit(*_args):
            if valid():
                respond(dialog, "ok")
                dialog.close()

        (second if confirm else first).connect("entry-activated", submit)
        dialog.connect("response", respond)
        dialog.present(self)

    def _export_backup(self):
        if self.backup_encrypt.get_active():
            self._ask_backup_password(True, self._export_backup_to, body=_(
                "Choose a password (6 characters or more). It will be asked to import the backup; without "
                "it, the file cannot be opened."))
        else:
            self._export_backup_to(None)

    def _export_backup_to(self, password):
        import threading

        from . import backup

        dialog = Gtk.FileDialog(title=_("Export Galet Backup"),
                                initial_name=backup.default_file_name(encrypted=bool(password)))
        sections = self._backup_sections()

        def chosen(source, result, *_args):
            try:
                gfile = source.save_finish(result)
            except GLib.Error:
                return  # cancelled
            path = gfile.get_path()

            def work():
                try:
                    data = backup.collect(self.app, sections)
                    backup.write(path, data, password)
                    GLib.idle_add(done, backup.summary(data), None)
                except (OSError, backup.BackupError) as err:
                    GLib.idle_add(done, None, str(err))

            def done(counts, error):
                if error:
                    self._toast(_("Could not save the backup: {error}").format(error=error))
                else:
                    self._toast(_("Backup saved: {tags} tags, {files} tagged items, {colors} folder colours").format(
                        tags=counts["tags"], files=counts["file_tags"], colors=counts["folder_colors"]))
                return GLib.SOURCE_REMOVE

            self._toast(_("Saving the backup…"))
            threading.Thread(target=work, daemon=True).start()

        dialog.save(self.app.get_active_window(), None, chosen)

    def _import_backup(self):
        from . import backup

        json_filter = Gtk.FileFilter(name=_("Galet backups"))
        json_filter.add_pattern("*.json")
        json_filter.add_pattern("*.gpg")
        filters = Gio.ListStore.new(Gtk.FileFilter)
        filters.append(json_filter)
        dialog = Gtk.FileDialog(title=_("Import Galet Backup"), filters=filters)
        sections = self._backup_sections()

        def chosen(source, result, *_args):
            try:
                gfile = source.open_finish(result)
            except GLib.Error:
                return
            open_file(gfile.get_path(), None)

        def open_file(path, password):
            try:
                data = backup.read(path, password)
            except backup.PasswordNeeded:
                self._ask_backup_password(
                    False, lambda pw: open_file(path, pw), heading=_("Encrypted Backup"),
                    body=_("Wrong password, try again.") if password else
                    _("This backup is encrypted. Type its password."))
                return
            except backup.BackupError as err:
                self._toast(_("This file can't be imported: {error}").format(error=err))
                return
            confirm_import(data)

        def confirm_import(data):
            counts = backup.summary(data)
            body = _("Backup of {date}: {tags} tags, {files} tagged items, {colors} folder colours, "
                     "{bookmarks} favourites, {photos} photo descriptions, {servers} servers.\n\nTags, colours, "
                     "favourites and servers are added to yours; settings are replaced.").format(
                date=str(data.get("created", "?")).replace("T", " ")[:16], tags=counts["tags"],
                files=counts["file_tags"], colors=counts["folder_colors"], bookmarks=counts["bookmarks"],
                photos=counts["photo_descriptions"], servers=counts["servers"])
            confirm = Adw.AlertDialog(heading=_("Import this backup?"), body=body)
            confirm.add_response("cancel", _("Cancel"))
            confirm.add_response("import", _("Import"))
            confirm.set_response_appearance("import", Adw.ResponseAppearance.SUGGESTED)
            confirm.set_close_response("cancel")

            def on_response(_d, response):
                if response != "import":
                    return
                report = backup.restore(self.app, data, sections)
                self._toast(_("Backup imported: {tags} tags, {files} tagged items, {colors} folder colours").format(
                    tags=report["tags"], files=report["file_tags"], colors=report["folder_colors"]))

            confirm.connect("response", on_response)
            confirm.present(self)

        dialog.open(self.app.get_active_window(), None, chosen)

    def _advanced_page(self):
        page = Adw.PreferencesPage(title=_("Advanced"), icon_name="emblem-system-symbolic")
        group = Adw.PreferencesGroup(title=_("Files"))
        group.add(_switch(self.settings, "show_extensions", _("Show all filename extensions")))
        group.add(_switch(self.settings, "show_hidden", _("Show hidden files")))
        group.add(_switch(self.settings, "folders_first", _("Keep folders on top"),
                          _("In icon, list and column views")))
        page.add(group)
        page.add(self._backup_group())
        return page
