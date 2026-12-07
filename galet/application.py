"""Application entry point, settings and keyboard shortcuts."""

import json
import os
from pathlib import Path

from gi.repository import Adw, Gdk, Gio, GLib, GObject, Gtk

from . import APP_ID, __version__
from .i18n import _
from .model import Location
from .tags import TagStore

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

ACCELS = {
    "win.back": ["<Alt>Left", "<Control>bracketleft"],
    "win.forward": ["<Alt>Right", "<Control>bracketright"],
    "win.up": ["<Alt>Up", "<Control>Up"],
    "win.open": ["<Control>Down", "<Control>o"],
    "win.new-tab": ["<Control>t"],
    "win.close-tab": ["<Control>w"],
    "win.view-mode::grid": ["<Control>1"],
    "win.view-mode::list": ["<Control>2"],
    "win.view-mode::columns": ["<Control>3"],
    "win.view-mode::gallery": ["<Control>4"],
    "win.get-info": ["<Control>i"],
    "win.show-preview": ["<Control><Shift>p"],
    "win.show-hidden": ["<Control>h", "<Control><Shift>period"],
    "win.search": ["<Control>f"],
    "win.go-to": ["<Control>l", "<Control><Shift>g"],
    "win.new-folder": ["<Control><Shift>n"],
    "win.reload": ["F5", "<Control>r"],
    "win.edit-tags": ["<Control><Alt>t"],
    "app.new-window": ["<Control>n"],
    "app.quit": ["<Control>q"],
    "app.preferences": ["<Control>comma"],
    "app.help": ["F1", "<Control>question"],
    "win.connect-server": ["<Control>k"],
    "win.new-folder-with-selection": ["<Control><Alt>n"],
    "win.go-home": ["<Control><Shift>h"],
    "win.go-desktop": ["<Control><Shift>d"],
    "win.go-documents": ["<Control><Shift>o"],
    "win.go-downloads": ["<Control><Alt>l"],
    "win.go-recent": ["<Control><Shift>f"],
    "win.go-network": ["<Control><Shift>k"],
    "win.toggle-terminal": ["<Control>grave", "<Control>twosuperior", "F4"],  # ² = key under Esc on AZERTY
    "win.dual-pane": ["F3"],
}

KEEP_IN_TERMINAL = ("win.toggle-terminal",)


SIDEBAR_ITEMS = ("recent", "home", "desktop", "documents", "downloads", "pictures", "music",
                 "videos", "bookmarks", "computer", "mounts", "network", "servers", "trash", "tags")

DEFAULTS = {
    "view_mode": "grid",
    "show_hidden": False,
    "window_size": [1100, 700],
    "new_window_location": "home",
    "open_in_tabs": True,
    "icon_size": 64,
    "folders_first": True,
    "show_extensions": True,
    "show_bottom_bar": True,
    "sidebar": {name: True for name in SIDEBAR_ITEMS},
    "servers": [],
    "show_preview": False,
    "smart_folders": [],
    "theme": "system",
    "color_scheme": "auto",
    "sort_by": "name",
    "folder_views": {},
    "folder_color_from_tags": True,
    "default_folder_color": "",
    "folder_palette": [],
    "search_style": "spotlight",
    "search_default_mode": "simple",
    "ai_enabled": False,
    "ai_url": "http://localhost:11434",
    "ai_model": "llama3.2",
    "check_updates": True,
    "last_update_check": 0,
    "ai_provider": "ollama",
    "ai_models": {},
    "ai_cloud_ok": [],
    "group_by": "none",
    "recent_servers": [],
}


class Settings(GObject.Object):
    """JSON-backed settings (~/.config/galet/settings.json).

    Emits ``changed(key)`` so every window can apply a new value live.
    """

    __gsignals__ = {"changed": (GObject.SignalFlags.RUN_FIRST, None, (str,))}

    def __init__(self):
        super().__init__()
        self.path = Path(GLib.get_user_config_dir()) / "galet" / "settings.json"
        try:
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(self.data, dict):
                self.data = {}
        except (OSError, ValueError):
            self.data = {}

    def get(self, key, default=None):
        if key in self.data:
            return self.data[key]
        return DEFAULTS.get(key, default)

    def set(self, key, value):
        if self.data.get(key) == value:
            return
        self.data[key] = value
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self.data, indent=1), encoding="utf-8")
            os.replace(tmp, self.path)
        except OSError as err:
            print(f"galet: cannot save settings: {err}")
        self.emit("changed", key)

    def sidebar_shows(self, item):
        return bool(self.get("sidebar", {}).get(item, True))

    def set_sidebar(self, item, visible):
        sidebar = dict(DEFAULTS["sidebar"])
        sidebar.update(self.get("sidebar", {}))
        sidebar[item] = visible
        self.set("sidebar", sidebar)


class GaletApplication(Adw.Application):
    def __init__(self):
        super().__init__(application_id=APP_ID, flags=Gio.ApplicationFlags.HANDLES_OPEN)
        self.tagstore = None
        self.settings = None
        self.clipboard_files = None
        self.undo_stack = []

    def do_startup(self):
        Adw.Application.do_startup(self)
        GLib.set_application_name("Galet")
        from . import logs

        logs.setup(__version__)
        self.tagstore = TagStore()
        self.settings = Settings()
        from . import vault

        vault.get(self.settings)  # opens the encrypted server list (moves old clear-text cards into it)
        from .views import FOLDER_STYLE

        FOLDER_STYLE.update(settings=self.settings, tagstore=self.tagstore)
        from . import phone

        phone.phones()  # start watching paired phones early

        display = Gdk.Display.get_default()
        Gtk.IconTheme.get_for_display(display).add_search_path(str(DATA_DIR / "icons"))
        Gtk.Window.set_default_icon_name(APP_ID)
        from .themes import ThemeManager

        self.themes = ThemeManager(self.settings)
        css = Gtk.CssProvider()
        css.load_from_path(str(Path(__file__).resolve().parent / "style.css"))
        Gtk.StyleContext.add_provider_for_display(display, css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

        for name, callback in (("new-window", lambda *_a: self._new_window()),
                               ("about", self._on_about),
                               ("preferences", self._on_preferences),
                               ("help", self._on_help),
                               ("check-updates", self._on_check_updates),
                               ("quit", lambda *_a: self.quit())):
            action = Gio.SimpleAction.new(name, None)
            action.connect("activate", callback)
            self.add_action(action)
        for action, accels in ACCELS.items():
            self.set_accels_for_action(action, accels)
        self._accels_suspended = False

        # Answer "show in folder" requests from other apps (VS Code, browsers…).
        from .dbus_service import FileManagerService

        self.file_manager_service = FileManagerService(self)
        self.file_manager_service.start()
        # When started by D-Bus (--gapplication-service), stay alive long enough to get the call.
        self.set_inactivity_timeout(15000)

    def do_activate(self):
        self._new_window()
        from . import updates

        updates.check_automatically(self)

    def do_open(self, files, _n_files, _hint):
        window = self.get_active_window()
        for gfile in files:
            reveal = None
            if gfile.query_file_type(Gio.FileQueryInfoFlags.NONE, None) != Gio.FileType.DIRECTORY:
                reveal, gfile = gfile, gfile.get_parent() or gfile  # open the folder, select the file
            if window is not None and self.settings.get("open_in_tabs"):
                window.new_tab(Location(gfile))
                window.present()
            else:
                window = self._new_window(Location(gfile))
            if reveal is not None:
                window.current_pane.reveal(reveal)

    def do_shutdown(self):
        if getattr(self, "file_manager_service", None) is not None:
            self.file_manager_service.stop()
        if self.tagstore is not None:
            self.tagstore.flush()
        Adw.Application.do_shutdown(self)

    def _new_window(self, location=None):
        return self.new_window(location)

    def new_window(self, location=None, empty=False):
        from .window import GaletWindow

        window = GaletWindow(self, location, empty=empty)
        window.present()
        return window

    def suspend_accels(self, suspend):
        """While typing in the built-in terminal, Ctrl+letter keys belong to the shell
        (Ctrl+R, Ctrl+L, Ctrl+W…): keep only Ctrl+Shift shortcuts and the terminal toggle."""
        if suspend == self._accels_suspended:
            return
        self._accels_suspended = suspend
        for action, accels in ACCELS.items():
            if suspend and action not in KEEP_IN_TERMINAL:
                accels = [a for a in accels if "<Control>" in a and "<Shift>" in a]
            self.set_accels_for_action(action, accels)

    def _on_preferences(self, *_args):
        from .preferences import PreferencesDialog

        PreferencesDialog(self).present(self.get_active_window())

    def _on_help(self, *_args):
        """Settings → Help: keyboard shortcuts and how to use Galet."""
        from .preferences import PreferencesDialog

        dialog = PreferencesDialog(self)
        dialog.set_visible_page(dialog.help_page)
        dialog.present(self.get_active_window())

    def _on_check_updates(self, *_args):
        """Main menu → "Check for Updates…": ask GitHub, then report."""
        from . import updates

        window = self.get_active_window()
        if window is not None:
            window.toast(_("Checking for updates…"))

        def done(error, release):
            win = self.get_active_window()
            if win is None:
                return
            if error is not None or release is None:
                win.toast(_("Could not check for updates (offline?)"))
                return
            version = release["version"].lstrip("vV")
            if not updates.is_newer(release["version"], __version__):
                win.toast(_("Galet is up to date ({version})").format(version=__version__))
                return
            dialog = Adw.AlertDialog(
                heading=_("Galet {version} is available").format(version=version),
                body=release["body"] or _("A new version of Galet is ready."))
            dialog.add_response("later", _("Later"))
            dialog.add_response("download", _("Download"))
            dialog.set_response_appearance("download", Adw.ResponseAppearance.SUGGESTED)
            dialog.set_default_response("download")
            dialog.set_close_response("later")
            dialog.connect("response", lambda _d, r: updates.open_download_page(win) if r == "download" else None)
            dialog.present(win)

        updates.check(done)

    def _on_about(self, *_args):
        about = Adw.AboutDialog(
            application_name="Galet",
            application_icon=APP_ID,
            version=__version__,
            developer_name="Florian Dérail",
            comments=_("A Finder-inspired file manager with tabs, columns and colour tags.\n"
                       "Free and open source software."),
            license_type=Gtk.License.GPL_3_0,
            copyright="© 2026 Florian Dérail",
            developers=["Florian Dérail https://florianderail.fr"],
            website="https://floderail.github.io/galet/",
            issue_url="https://github.com/FloDerail/galet/issues",
        )
        about.add_link(_("Source Code"), "https://github.com/FloDerail/galet")
        about.present(self.get_active_window())
