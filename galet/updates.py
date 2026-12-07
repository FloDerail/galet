"""Check for a newer release of Galet and offer to download it.

Manual check: main menu → "Check for Updates…". Automatic check at startup,
once a day at most (setting ``check_updates``, on by default): a toast with a
"Download" button appears when a newer version exists. Automatic checks stay
silent when offline.

Inside the Flatpak, updates are installed from Flathub (Software), so the
download button points at the Flathub app page; outside it, at the latest
GitHub release.
"""

import json
import threading
import time
import urllib.request

from gi.repository import Adw, GLib, Gtk

from . import __version__
from .i18n import _
from .sandbox import IN_FLATPAK

REPO = "FloDerail/galet"
API_URL = f"https://api.github.com/repos/{REPO}/releases/latest"
GITHUB_RELEASES = f"https://github.com/{REPO}/releases"
FLATHUB_PAGE = "https://flathub.org/apps/io.github.FloDerail.Galet"  # TODO: publié sur Flathub
SITE_PAGE = "https://floderail.github.io/galet/"
CHECK_INTERVAL = 60  # cooldown mini (évite le double appel si do_activate est relancé vite) : vérifié à chaque lancement


def parse_version(text):
    """'v0.13.0' → (0, 13, 0); anything unparseable → ()"""
    parts = []
    for chunk in str(text).lstrip("vV").split("."):
        digits = ""
        for char in chunk:
            if char.isdigit():
                digits += char
            else:
                break
        if not digits:
            return ()
        parts.append(int(digits))
    return tuple(parts[:3]) if parts else ()


def is_newer(latest, current):
    a, b = parse_version(latest), parse_version(current)
    return len(a) == 3 and len(b) == 3 and a > b


def fetch_latest_release():
    """Query the GitHub API; returns a dict, raises on any error (offline, rate limit…)."""
    request = urllib.request.Request(
        API_URL, headers={"User-Agent": f"galet/{__version__}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    return {
        "version": data.get("tag_name") or "",
        "url": data.get("html_url") or GITHUB_RELEASES,
        "name": data.get("name") or "",
        "body": data.get("body") or "",
    }


def check(callback):
    """Background check; ``callback(error, release)`` runs on the main thread.
    ``release`` is None when the check failed."""
    def worker():
        try:
            release, error = fetch_latest_release(), None
        except Exception as err:  # noqa: BLE001  any network/JSON failure
            release, error = None, err
        GLib.idle_add(callback, error, release)

    threading.Thread(target=worker, daemon=True).start()


def download_url():
    # Flathub renvoie 404 tant que Galet n'y est pas publié : on pointe vers les
    # releases GitHub dans tous les cas, le Flatpak se met à jour via GNOME Software.
    return GITHUB_RELEASES


def open_download_page(parent):
    Gtk.UriLauncher(uri=download_url()).launch(parent, None, lambda *_a: None)


def changelog_markup(body):
    """Render a GitHub release body (markdown) as simple Pango markup:
    '## x' headings become bold, '- x' list items become bullets."""
    out = []
    for line in (body or "").splitlines():
        esc = GLib.markup_escape_text(line).strip()
        if not esc:
            continue
        if esc.startswith("## "):
            out.append(f"<b><big>{esc[3:].strip()}</big></b>")
        elif esc.startswith("- "):
            out.append(f"• {esc[2:].strip()}")
        else:
            out.append(esc)
    return "\n".join(out) or GLib.markup_escape_text(_("A new version of Galet is ready."))


def present_release(parent, release):
    """Popup shown when a newer version exists: changelog of the release plus a
    Download button (manual check and automatic startup check both use it)."""
    version = release["version"].lstrip("vV")
    dialog = Adw.AlertDialog(
        heading=_("Galet {version} is available").format(version=version),
        body=_("What's new:"))
    label = Gtk.Label(label=changelog_markup(release["body"]), use_markup=True, wrap=True,
                      xalign=0.0, selectable=True)
    scroll = Gtk.ScrolledWindow(child=label, min_content_height=140, max_content_height=380,
                                propagate_natural_height=True, hscrollbar_policy=Gtk.PolicyType.NEVER)
    dialog.set_extra_child(scroll)
    dialog.add_response("later", _("Later"))
    dialog.add_response("download", _("Download"))
    dialog.set_response_appearance("download", Adw.ResponseAppearance.SUGGESTED)
    dialog.set_default_response("download")
    dialog.set_close_response("later")
    dialog.connect("response", lambda _d, r: open_download_page(parent) if r == "download" else None)
    dialog.present(parent)
    return dialog


def check_automatically(app):
    """Once a day at most, quietly notify when a newer version exists."""
    settings = app.settings
    if not settings.get("check_updates", True):
        return
    now = int(time.time())
    if now - int(settings.get("last_update_check", 0) or 0) < CHECK_INTERVAL:
        return
    settings.set("last_update_check", now)

    def done(error, release):
        window = app.get_active_window()
        if window is None or error is not None or release is None:
            return
        if not is_newer(release["version"], __version__):
            return
        present_release(window, release)

    check(done)
