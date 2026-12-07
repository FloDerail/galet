"""Desktop-environment detection and per-desktop defaults.

Galet is a GTK4 / libadwaita application: it follows the system colour scheme,
accent colour and icon theme through the xdg-desktop-portal on any desktop.
This module only adds the small per-desktop specifics, mainly KDE Plasma:
the default terminal is read from ``kdeglobals`` instead of GSettings, and
windows get a ``plasma`` CSS class so the styling can be tuned to Breeze.
"""

import configparser
import os
from pathlib import Path


def current_desktop():
    """Lower-cased value of XDG_CURRENT_DESKTOP (first entry), e.g. 'kde', 'gnome'."""
    value = os.environ.get("XDG_CURRENT_DESKTOP", "") or os.environ.get("XDG_SESSION_DESKTOP", "")
    return value.split(":")[0].strip().lower()


def is_kde():
    return "kde" in current_desktop() or "plasma" in current_desktop()


def is_gnome():
    desktop = current_desktop()
    return desktop in ("gnome", "zorin", "ubuntu")


def kde_default_terminal():
    """The terminal Plasma launches by default, from ~/.config/kdeglobals
    ([Default Applications] termApplication / TerminalApplication), or None."""
    for name in ("kdeglobals", "kscreenlockerrc"):
        path = Path.home() / ".config" / name
        if not path.is_file():
            continue
        parser = configparser.ConfigParser()
        try:
            parser.read(path)
        except configparser.Error:
            continue
        for section in ("Default Applications", "General"):
            if parser.has_section(section):
                for key in ("termApplication", "TerminalApplication"):
                    program = parser.get(section, key, fallback="").strip()
                    if program:
                        return program.split()[0]
    return None
