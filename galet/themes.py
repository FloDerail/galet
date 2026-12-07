"""Appearance themes: System, macOS, Windows 11, KDE Breeze and more.

A theme is a small set of values (accent colour, sidebar/content colours,
corner radius, font, window-button style and side) turned into a CSS layer on
top of libadwaita. Light and dark variants are regenerated when the system
switches between them.
"""

from gi.repository import Adw, Gdk, Gtk

from .i18n import N_

THEMES = {
    "system": {"label": N_("System")},
    "macos": {
        "label": "macOS",
        "accent": "#007aff",
        "light": {"content": "#ffffff", "sidebar": "#ecebee", "header": "#f6f5f7", "line": "#d9d8db",
                  "fg": "#1d1d1f", "dim": "#6e6e73"},
        "dark": {"content": "#1e1e1e", "sidebar": "#2b2a2c", "header": "#2a292b", "line": "#3a393b",
                 "fg": "#f5f5f7", "dim": "#a1a1a6"},
        "radius": 7,
        "font": "Inter",
        "controls": "left",
        "buttons": "traffic",
        "selection": "mac",
    },
    "windows": {
        "label": "Windows 11",
        "accent": "#0067c0",
        "light": {"content": "#ffffff", "sidebar": "#f3f3f3", "header": "#f3f3f3", "line": "#e5e5e5",
                  "fg": "#1a1a1a", "dim": "#5f5f5f"},
        "dark": {"content": "#191919", "sidebar": "#202020", "header": "#202020", "line": "#2d2d2d",
                 "fg": "#ffffff", "dim": "#a6a6a6"},
        "radius": 4,
        "font": "Noto Sans",
        "controls": "right",
        "buttons": "windows",
        "selection": "windows",
    },
    "breeze": {
        "label": "KDE Breeze",
        "accent": "#3daee9",
        "light": {"content": "#fcfcfc", "sidebar": "#eff0f1", "header": "#eff0f1", "line": "#cfcfcf",
                  "fg": "#31363b", "dim": "#6a737d"},
        "dark": {"content": "#31363b", "sidebar": "#2a2e33", "header": "#2a2e33", "line": "#4a4f55",
                 "fg": "#fcfcfc", "dim": "#a6acb2"},
        "radius": 4,
        "font": "",
        "controls": "right",
        "buttons": "breeze",
        "selection": "windows",
    },
    "orchis": {
        "label": "Orchis",
        "accent": "#9141ac",
        "light": {"content": "#ffffff", "sidebar": "#ebebeb", "header": "#fafafa", "line": "#e0e0e0",
                  "fg": "#333333", "dim": "#6e6e73"},
        "dark": {"content": "#2e2e2e", "sidebar": "#262626", "header": "#2d2d2d", "line": "#454545",
                 "fg": "#ffffff", "dim": "#a8a8a8"},
        "radius": 8,
        "controls": "right",
        "buttons": "gnome",
        "selection": "default",
    },
    "catppuccin": {
        "label": "Catppuccin Mocha",
        "accent": "#cba6f7",
        "light": {"content": "#eff1f5", "sidebar": "#e6e9ef", "header": "#e6e9ef", "line": "#ccd0da",
                  "fg": "#4c4f69", "dim": "#6c6f85"},
        "dark": {"content": "#1e1e2e", "sidebar": "#181825", "header": "#181825", "line": "#313244",
                 "fg": "#cdd6f4", "dim": "#a6adc8"},
        "radius": 8,
        "controls": "right",
        "buttons": "gnome",
        "selection": "default",
    },
    "nord": {
        "label": "Nord",
        "accent": "#88c0d0",
        "light": {"content": "#eceff4", "sidebar": "#e5e9f0", "header": "#e5e9f0", "line": "#d8dee9",
                  "fg": "#2e3440", "dim": "#4c566a"},
        "dark": {"content": "#2e3440", "sidebar": "#3b4252", "header": "#3b4252", "line": "#434c5e",
                 "fg": "#eceff4", "dim": "#9aa5b8"},
        "radius": 6,
        "controls": "right",
        "buttons": "gnome",
        "selection": "default",
    },
    "sweet": {
        "label": "Sweet Ambar Blue",
        "accent": "#2a7ae2",
        "light": {"content": "#ffffff", "sidebar": "#f5f6f8", "header": "#fafbfc", "line": "#e3e5e8",
                  "fg": "#2e3338", "dim": "#68707c"},
        "dark": {"content": "#22252f", "sidebar": "#1c1f28", "header": "#1e212b", "line": "#3a3f4d",
                 "fg": "#e2e5ec", "dim": "#9aa2b1"},
        "radius": 8,
        "controls": "right",
        "buttons": "gnome",
        "selection": "default",
    },
    "whitesur": {
        "label": "WhiteSur",
        "accent": "#0073e5",
        "light": {"content": "#ffffff", "sidebar": "#ececec", "header": "#f6f6f6", "line": "#d8d8d8",
                  "fg": "#262626", "dim": "#6e6e6e"},
        "dark": {"content": "#2e2e2e", "sidebar": "#262626", "header": "#2b2b2b", "line": "#444444",
                 "fg": "#f5f5f5", "dim": "#a8a8a8"},
        "radius": 7,
        "controls": "left",
        "buttons": "traffic",
        "selection": "mac",
    },
    "custom": {"label": N_("Custom")},
}

THEME_ORDER = ("system", "macos", "windows", "breeze", "orchis", "catppuccin", "nord", "sweet", "whitesur",
               "custom")
COLOR_SCHEMES = (("auto", N_("Follow System")), ("light", N_("Light")), ("dark", N_("Dark")))
CONTROL_SIDES = (
    ("theme", N_("Follow theme")),
    ("left", N_("Left")),
    ("right", N_("Right")),
    ("system", N_("System")),
)
BUTTON_STYLES = (
    ("theme", N_("Follow theme")),
    ("gnome", N_("GNOME (round)")),
    ("windows", N_("Windows (rectangles)")),
    ("breeze", N_("KDE Breeze")),
    ("traffic", N_("macOS / Apple (coloured dots)")),
    ("system", N_("System")),
)

CUSTOM_DEFAULTS = {
    "custom_accent": "#8e44ad",
    "custom_controls": "system",
    "custom_buttons": "gnome",
    "custom_radius": 10,
    "custom_font": "",
    "custom_sidebar_tint": True,
}

LAYOUTS = {"left": "close,minimize,maximize:", "right": ":minimize,maximize,close"}


def _mix(color_a, color_b, amount):
    a, b = Gdk.RGBA(), Gdk.RGBA()
    a.parse(color_a)
    b.parse(color_b)
    mix = [a.red * (1 - amount) + b.red * amount, a.green * (1 - amount) + b.green * amount,
           a.blue * (1 - amount) + b.blue * amount]
    return "#" + "".join(f"{round(c * 255):02x}" for c in mix)


def resolve_buttons(settings):
    """Effective window-button style ('system', 'gnome', 'windows', 'breeze', 'traffic')."""
    choice = settings.get("window_buttons", "theme")
    if choice and choice != "theme":
        return choice
    name = settings.get("theme", "system")
    if name == "custom":
        return settings.get("custom_buttons", CUSTOM_DEFAULTS["custom_buttons"])
    theme = THEMES.get(name) or {}
    return theme.get("buttons", "system")


def resolve_controls(settings):
    """Effective window-button side ('system', 'left', 'right')."""
    choice = settings.get("window_controls", "theme")
    if choice and choice != "theme":
        return choice
    name = settings.get("theme", "system")
    if name == "custom":
        return settings.get("custom_controls", CUSTOM_DEFAULTS["custom_controls"])
    theme = THEMES.get(name) or {}
    return theme.get("controls", "system")


def resolve(settings, dark):
    """The effective values of the selected theme (None for the System theme)."""
    name = settings.get("theme", "system")
    if name == "custom":
        get = lambda key: settings.get(key, CUSTOM_DEFAULTS[key])  # noqa: E731
        accent = get("custom_accent")
        base = THEMES["windows"]["dark" if dark else "light"]
        tint = 0.10 if get("custom_sidebar_tint") else 0.0
        return {
            "dark": dark,
            "accent": accent,
            "content": base["content"],
            "sidebar": _mix(base["sidebar"], accent, tint),
            "header": _mix(base["header"], accent, tint / 2),
            "line": base["line"],
            "fg": base["fg"],
            "dim": base["dim"],
            "radius": int(get("custom_radius")),
            "font": get("custom_font"),
            "controls": resolve_controls(settings),
            "buttons": resolve_buttons(settings),
            "selection": "default",
        }
    theme = THEMES.get(name)
    if theme is None or "accent" not in theme:
        return None
    values = dict(theme)
    values.update(theme["dark" if dark else "light"])
    values["dark"] = dark
    values["controls"] = resolve_controls(settings)
    values["buttons"] = resolve_buttons(settings)
    return values


def _build_button_css(buttons, fg):
    """CSS for window titlebar buttons; explicitly resets OS theme image/opacity hacks
    (e.g. WhiteSur/macOS GTK4 themes that hide ``button > image`` and draw dots via
    ``background-image``)."""
    if buttons == "traffic":
        return f"""
window.galet-window windowcontrols > button,
window.galet-window windowcontrols > button.close,
window.galet-window windowcontrols > button.minimize,
window.galet-window windowcontrols > button.maximize,
window.galet-window windowcontrols > button:hover,
window.galet-window windowcontrols > button:backdrop {{
  min-width: 14px; min-height: 14px; padding: 0; margin: 0 4px;
  border-radius: 9999px; border: none; outline: none;
  background: none; background-image: none; box-shadow: none; opacity: 1;
}}
window.galet-window windowcontrols > button > image,
window.galet-window windowcontrols > button.close > image,
window.galet-window windowcontrols > button.minimize > image,
window.galet-window windowcontrols > button.maximize > image {{
  min-width: 12px; min-height: 12px; padding: 0; margin: 0;
  border-radius: 9999px; border: none; background-image: none;
  color: transparent; opacity: 1; -gtk-icon-size: 8px; -gtk-icon-shadow: none;
  box-shadow: inset 0 0 0 1px rgba(0, 0, 0, 0.14);
}}
window.galet-window windowcontrols > button.close > image {{ background-color: #ff5f57; }}
window.galet-window windowcontrols > button.minimize > image {{ background-color: #febc2e; }}
window.galet-window windowcontrols > button.maximize > image {{ background-color: #28c840; }}
window.galet-window windowcontrols:hover > button > image,
window.galet-window windowcontrols > button:hover > image {{ color: rgba(0, 0, 0, 0.60); }}
window.galet-window:backdrop windowcontrols > button > image {{ background-color: alpha({fg}, 0.24); }}
"""
    if buttons == "windows":
        return f"""
window.galet-window windowcontrols > button,
window.galet-window windowcontrols > button.close,
window.galet-window windowcontrols > button.minimize,
window.galet-window windowcontrols > button.maximize,
window.galet-window windowcontrols > button:backdrop {{
  min-width: 44px; min-height: 30px; padding: 0; margin: 0;
  border-radius: 0; border: none; outline: none;
  background-color: transparent; background-image: none; box-shadow: none;
  color: {fg}; opacity: 1;
}}
window.galet-window sheet windowcontrols > button,
window.galet-window dialog windowcontrols > button {{
  min-width: 34px; min-height: 30px;
}}
window.galet-window windowcontrols > button > image,
window.galet-window windowcontrols > button.close > image,
window.galet-window windowcontrols > button.minimize > image,
window.galet-window windowcontrols > button.maximize > image {{
  min-width: 16px; min-height: 16px; padding: 0; margin: 0;
  border-radius: 0; border: none;
  background-color: transparent; background-image: none; box-shadow: none;
  color: inherit; opacity: 1; -gtk-icon-size: 14px; -gtk-icon-shadow: none;
}}
window.galet-window windowcontrols > button:hover {{
  background-color: alpha({fg}, 0.10); background-image: none; color: {fg};
}}
window.galet-window windowcontrols > button.close:hover {{
  background-color: #c42b1c; background-image: none; color: #ffffff;
}}
window.galet-window windowcontrols > button.close:hover > image {{ color: #ffffff; }}
"""
    if buttons == "gnome":
        return f"""
window.galet-window windowcontrols > button,
window.galet-window windowcontrols > button.close,
window.galet-window windowcontrols > button.minimize,
window.galet-window windowcontrols > button.maximize,
window.galet-window windowcontrols > button:backdrop {{
  min-width: 24px; min-height: 24px; padding: 0; margin: 0 3px;
  border-radius: 9999px; border: none; outline: none;
  background-color: alpha({fg}, 0.10); background-image: none; box-shadow: none;
  color: {fg}; opacity: 1;
}}
window.galet-window windowcontrols > button > image,
window.galet-window windowcontrols > button.close > image,
window.galet-window windowcontrols > button.minimize > image,
window.galet-window windowcontrols > button.maximize > image {{
  min-width: 16px; min-height: 16px; padding: 0; margin: 0;
  border-radius: 9999px; border: none;
  background-color: transparent; background-image: none; box-shadow: none;
  color: inherit; opacity: 1; -gtk-icon-size: 14px; -gtk-icon-shadow: none;
}}
window.galet-window windowcontrols > button:hover {{
  background-color: alpha({fg}, 0.18); background-image: none; color: {fg};
}}
window.galet-window windowcontrols > button:active {{
  background-color: alpha({fg}, 0.25); background-image: none;
}}
"""
    if buttons == "breeze":
        return f"""
window.galet-window windowcontrols > button,
window.galet-window windowcontrols > button.close,
window.galet-window windowcontrols > button.minimize,
window.galet-window windowcontrols > button.maximize,
window.galet-window windowcontrols > button:backdrop {{
  min-width: 26px; min-height: 26px; padding: 0; margin: 0 2px;
  border-radius: 9999px; border: none; outline: none;
  background-color: transparent; background-image: none; box-shadow: none;
  color: {fg}; opacity: 1;
}}
window.galet-window windowcontrols > button > image,
window.galet-window windowcontrols > button.close > image,
window.galet-window windowcontrols > button.minimize > image,
window.galet-window windowcontrols > button.maximize > image {{
  min-width: 16px; min-height: 16px; padding: 0; margin: 0;
  border-radius: 9999px; border: none;
  background-color: transparent; background-image: none; box-shadow: none;
  color: inherit; opacity: 1; -gtk-icon-size: 14px; -gtk-icon-shadow: none;
}}
window.galet-window windowcontrols > button:hover {{
  background-color: alpha({fg}, 0.14); background-image: none; color: {fg};
}}
window.galet-window windowcontrols > button.close:hover {{
  background-color: #da4453; background-image: none; color: #ffffff;
}}
window.galet-window windowcontrols > button.close:hover > image {{ color: #ffffff; }}
"""
    return ""


def build_css(values, buttons="system", dark=False):
    if values is None:
        fg = "#ffffff" if dark else "rgba(0, 0, 0, 0.85)"
        dim = "rgba(255, 255, 255, 0.70)" if dark else "rgba(0, 0, 0, 0.55)"
        bar_bg = "#303030" if dark else "#ebebeb"
        line = "rgba(255, 255, 255, 0.12)" if dark else "rgba(0, 0, 0, 0.12)"
        parts = [f"""
.galet-window viewswitcherbar,
.galet-window viewswitcherbar > actionbar,
.galet-window viewswitcherbar > actionbar > revealer > box,
.galet-window actionbar > revealer > box {{
  background-color: {bar_bg}; background-image: none; color: {fg};
  border-top: 1px solid {line}; box-shadow: none;
}}
.galet-window viewswitcherbar button {{ color: {dim}; background-color: transparent; background-image: none; }}
.galet-window viewswitcherbar button:hover,
.galet-window viewswitcherbar button:checked {{ color: {fg}; }}
.galet-window list.boxed-list row,
.galet-window list.boxed-list row > box,
.galet-window list.boxed-list row .title,
.galet-window list.boxed-list row label.title,
.galet-window button.galet-theme-card,
.galet-window button.pathbar-button {{ color: {fg}; }}
.galet-window list.boxed-list row .subtitle,
.galet-window list.boxed-list row label.subtitle {{ color: {dim}; opacity: 1; }}
"""]
        if buttons and buttons != "system":
            parts.append(_build_button_css(buttons, "#ffffff" if dark else "#1e1e1e"))
        return "\n".join(parts)
    radius = values["radius"]
    v = values
    is_dark = bool(v.get("dark", dark))
    dialog_bg = _mix(v["content"], "#ffffff", 0.03) if is_dark else v["sidebar"]
    card_bg = _mix(v["content"], "#ffffff", 0.07) if is_dark else "#ffffff"
    card_hover = _mix(v["content"], "#ffffff", 0.11) if is_dark else _mix("#ffffff", v["fg"], 0.04)
    popover_bg = _mix(v["content"], "#ffffff", 0.08) if is_dark else "#ffffff"
    shade = "rgba(0, 0, 0, 0.36)" if is_dark else "rgba(0, 0, 0, 0.08)"
    # Explicit colours (not only @define-color): distributions such as Zorin OS or
    # custom GTK4 themes (WhiteSur, Orchis, Breeze-GTK…) restyle libadwaita directly,
    # so every surface, dialog, row, switcher bar and text colour is set here.
    css = [f"""
@define-color accent_bg_color {v['accent']};
@define-color accent_color {v['accent']};
@define-color accent_fg_color #ffffff;
@define-color window_bg_color {v['content']};
@define-color window_fg_color {v['fg']};
@define-color view_bg_color {v['content']};
@define-color view_fg_color {v['fg']};
@define-color headerbar_bg_color {v['header']};
@define-color headerbar_fg_color {v['fg']};
@define-color headerbar_backdrop_color {v['header']};
@define-color headerbar_shade_color {v['line']};
@define-color headerbar_border_color {v['line']};
@define-color sidebar_bg_color {v['sidebar']};
@define-color sidebar_fg_color {v['fg']};
@define-color sidebar_backdrop_color {v['sidebar']};
@define-color sidebar_shade_color {v['line']};
@define-color sidebar_border_color {v['line']};
@define-color secondary_sidebar_bg_color {v['sidebar']};
@define-color secondary_sidebar_fg_color {v['fg']};
@define-color secondary_sidebar_backdrop_color {v['sidebar']};
@define-color secondary_sidebar_border_color {v['line']};
@define-color dialog_bg_color {dialog_bg};
@define-color dialog_fg_color {v['fg']};
@define-color card_bg_color {card_bg};
@define-color card_fg_color {v['fg']};
@define-color popover_bg_color {popover_bg};
@define-color popover_fg_color {v['fg']};
@define-color shade_color {shade};

window.galet-window,
.galet-window .view,
.galet-window gridview,
.galet-window columnview,
.galet-window columnview > listview,
.galet-window listview,
.galet-window scrolledwindow,
.galet-window .galet-info-panel,
.galet-window statuspage {{ background-color: {v['content']}; background-image: none; color: {v['fg']}; }}

.galet-window headerbar,
.galet-window tabbar,
.galet-window tabbar > revealer > box,
.galet-window searchbar,
.galet-window searchbar > revealer > box,
.galet-window .galet-bottombar {{ background-color: {v['header']}; background-image: none; color: {v['fg']};
  box-shadow: none; border-color: {v['line']}; }}

.galet-window .galet-bottombar scrolledwindow {{ background-color: transparent; color: {v['fg']}; }}
.galet-window .galet-bottombar {{ border-top: 1px solid {v['line']}; }}

.galet-window .sidebar-pane,
.galet-window .sidebar-pane headerbar,
.galet-window .sidebar-pane scrolledwindow,
.galet-window .navigation-sidebar {{ background-color: {v['sidebar']}; background-image: none; color: {v['fg']}; }}
.galet-window overlay-split-view > border {{ background-color: {v['line']}; border-color: {v['line']}; }}

/* Dialogs, sheets (Preferences, About, Alerts, Spotlight, Info, Servers…) */
.galet-window sheet,
.galet-window floating-sheet > sheet,
.galet-window sheet > contents,
.galet-window preferencespage,
.galet-window preferencespage > scrolledwindow,
.galet-window preferencesgroup {{ background-color: {dialog_bg}; background-image: none; color: {v['fg']}; }}
.galet-window floating-sheet > sheet {{ border: 1px solid {v['line']}; }}
.galet-window dialog headerbar,
.galet-window sheet headerbar {{ background-color: {v['header']}; background-image: none; color: {v['fg']};
  border-bottom: 1px solid {v['line']}; box-shadow: none; }}

/* Bottom tab bar in Preferences (AdwViewSwitcherBar / GtkActionBar) */
.galet-window viewswitcherbar,
.galet-window viewswitcherbar > actionbar,
.galet-window viewswitcherbar > actionbar > revealer > box,
.galet-window actionbar,
.galet-window actionbar > revealer > box {{
  background-color: {v['header']}; background-image: none; color: {v['fg']};
  border-top: 1px solid {v['line']}; box-shadow: none;
}}
.galet-window viewswitcher button,
.galet-window viewswitcherbar button {{
  color: {v['dim']}; background-color: transparent; background-image: none;
  border: none; box-shadow: none;
}}
.galet-window viewswitcher button:hover,
.galet-window viewswitcherbar button:hover {{
  color: {v['fg']}; background-color: alpha({v['fg']}, 0.08);
}}
.galet-window viewswitcher button:checked,
.galet-window viewswitcherbar button:checked {{
  color: {v['fg']}; background-color: alpha({v['fg']}, 0.14);
}}

/* Preferences rows and cards (boxed-list) */
.galet-window list.boxed-list {{
  background-color: {card_bg}; background-image: none; color: {v['fg']};
  border: 1px solid {v['line']}; box-shadow: none;
}}
.galet-window list.boxed-list row {{
  background-color: {card_bg}; background-image: none; color: {v['fg']};
  border-color: {v['line']};
}}
.galet-window list.boxed-list row.activatable:hover {{ background-color: {card_hover}; }}
.galet-window list.boxed-list row > box,
.galet-window list.boxed-list row .title,
.galet-window list.boxed-list row label.title {{ color: {v['fg']}; }}
.galet-window list.boxed-list row .subtitle,
.galet-window list.boxed-list row label.subtitle,
.galet-window preferencesgroup > box > box > label.description {{ color: {v['dim']}; opacity: 1; }}
.galet-window list.boxed-list row.combo listview,
.galet-window list.boxed-list row.combo listview > row {{ background-color: transparent; }}
.galet-window .card {{ background-color: {card_bg}; color: {v['fg']}; border: 1px solid {v['line']}; }}

/* Labels, separators, text inputs */
.galet-window label {{ color: inherit; }}
.galet-window .dim-label,
.galet-window .sidebar-heading,
.galet-window columnview > header > button {{ color: {v['dim']}; opacity: 1; }}
.galet-window separator {{ background-color: {v['line']}; }}
.galet-window entry,
.galet-window searchbar entry {{ background-color: alpha({v['fg']}, 0.07); color: {v['fg']}; }}
.galet-window entry text,
.galet-window list.boxed-list row.entry text,
.galet-window textview,
.galet-window textview text {{ color: {v['fg']}; }}
.galet-window textview.card {{ background-color: {card_bg}; color: {v['fg']}; }}

/* Buttons (flat, regular, pathbar, theme cards, suggested/destructive) */
.galet-window button:not(.suggested-action):not(.destructive-action):not(.suggested):not(.destructive) {{
  color: {v['fg']};
}}
.galet-window button.flat:not(.suggested-action):not(.destructive-action):not(.suggested):not(.destructive):not(.galet-theme-card) {{
  color: {v['fg']}; background-color: transparent; background-image: none; box-shadow: none;
}}
.galet-window button.flat:not(.suggested-action):not(.destructive-action):not(.suggested):not(.destructive):not(.galet-theme-card):hover {{
  background-color: alpha({v['fg']}, 0.08);
}}
.galet-window button.flat:not(.suggested-action):not(.destructive-action):not(.suggested):not(.destructive):not(.galet-theme-card):checked,
.galet-window button.flat:not(.suggested-action):not(.destructive-action):not(.suggested):not(.destructive):not(.galet-theme-card):active {{
  background-color: alpha({v['fg']}, 0.13); color: {v['fg']};
}}
.galet-window button.galet-theme-card {{
  color: {v['fg']}; background-color: transparent; background-image: none;
}}
.galet-window button.galet-theme-card:hover {{
  background-color: alpha({v['fg']}, 0.08);
}}
.galet-window button.galet-theme-card:checked,
.galet-window button.galet-theme-card:checked:hover {{
  box-shadow: inset 0 0 0 2px {v['accent']};
  background-color: alpha({v['accent']}, 0.12);
  color: {v['fg']};
}}
.galet-window button.suggested-action,
.galet-window button.suggested-action label,
.galet-window button.suggested,
.galet-window button.suggested label {{ background-color: {v['accent']}; color: #ffffff; }}
.galet-window button.destructive-action,
.galet-window button.destructive-action label,
.galet-window button.destructive,
.galet-window button.destructive label {{ color: #ffffff; }}
.galet-window button:disabled {{ opacity: 0.45; }}

/* Switches, sliders and popovers */
.galet-window switch {{
  background-color: alpha({v['fg']}, 0.22); background-image: none;
  border: 1px solid alpha({v['fg']}, 0.12); box-shadow: none;
}}
.galet-window switch:checked {{ background-color: {v['accent']}; border-color: {v['accent']}; }}
.galet-window switch > slider {{
  background-color: #ffffff; background-image: none;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.28);
}}
.galet-window scale > trough {{ background-color: alpha({v['fg']}, 0.20); background-image: none; }}
.galet-window scale > trough > highlight {{ background-color: {v['accent']}; background-image: none; }}
.galet-window scale > trough > slider {{
  background-color: #ffffff; background-image: none; border: 1px solid rgba(0, 0, 0, 0.22);
}}
.galet-window popover > contents {{
  background-color: {popover_bg}; background-image: none; color: {v['fg']};
  border: 1px solid {v['line']};
}}
.galet-window popover > arrow {{ background-color: {popover_bg}; border: 1px solid {v['line']}; }}
.galet-window popover modelbutton,
.galet-window popover listview > row,
.galet-window popover label {{ color: {v['fg']}; }}
.galet-window popover modelbutton:hover,
.galet-window popover listview > row:hover {{ background-color: alpha({v['fg']}, 0.09); }}
.galet-window popover listview > row:selected {{ background-color: alpha({v['accent']}, 0.22); color: {v['fg']}; }}

/* Selection & checked states */
window.galet-window .navigation-sidebar > row:selected,
window.galet-window .navigation-sidebar > row:selected:hover,
window.galet-window .navigation-sidebar > row:selected:focus {{ background: {v['accent']}; color: #ffffff; }}
window.galet-window gridview > child:selected,
window.galet-window columnview > listview > row:selected,
window.galet-window listview > row:selected {{ background: alpha({v['accent']}, 0.22); color: {v['fg']}; }}
window.galet-window headerbar button:checked,
window.galet-window headerbar button:checked:hover {{ background: alpha({v['fg']}, 0.13); color: {v['fg']}; }}

/* Corner radius */
.galet-window .navigation-sidebar > row,
.galet-window gridview > child,
.galet-window listview > row,
.galet-window button:not(.circular):not(.pill):not(.close):not(.minimize):not(.maximize),
.galet-window popover > contents {{ border-radius: {radius}px; }}
.galet-window .linked > button:not(:first-child) {{ border-top-left-radius: 0; border-bottom-left-radius: 0; }}
.galet-window .linked > button:not(:last-child) {{ border-top-right-radius: 0; border-bottom-right-radius: 0; }}
"""]
    if values.get("font"):
        css.append(f'.galet-window, .galet-window *:not(.monospace):not(vte-terminal) '
                   f'{{ font-family: "{values["font"]}"; }}')

    button_css = _build_button_css(values.get("buttons", buttons), v["fg"])
    if button_css:
        css.append(button_css)

    if values.get("selection") == "mac":
        css.append(f"""
window.galet-window .navigation-sidebar > row:selected,
window.galet-window .navigation-sidebar > row:selected:hover,
window.galet-window .navigation-sidebar > row:selected:focus {{ background: alpha({values['fg']}, 0.10);
  color: {values['fg']}; }}
window.galet-window columnview > listview > row:selected,
window.galet-window listview.galet-column-list > row:selected {{ background: {values['accent']};
  color: #ffffff; }}
window.galet-window gridview > child:selected {{ background: alpha({values['fg']}, 0.10); }}
""")
    elif values.get("selection") == "windows":
        css.append(f"""
window.galet-window .navigation-sidebar > row:selected,
window.galet-window .navigation-sidebar > row:selected:hover,
window.galet-window .navigation-sidebar > row:selected:focus {{ background: alpha({values['fg']}, 0.07);
  color: {values['fg']}; box-shadow: inset 3px 0 {values['accent']}; }}
window.galet-window gridview > child:selected,
window.galet-window columnview > listview > row:selected,
window.galet-window listview > row:selected {{ background: alpha({values['accent']}, 0.18);
  box-shadow: inset 0 0 0 1px alpha({values['accent']}, 0.45); color: {values['fg']}; }}
""")
    return "\n".join(css)


def decoration_layout(settings):
    """GTK window-button layout for the current theme/settings, or None to follow the system."""
    return LAYOUTS.get(resolve_controls(settings))


class ThemeManager:
    def __init__(self, settings):
        self.settings = settings
        self.provider = Gtk.CssProvider()
        Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), self.provider,
                                                  Gtk.STYLE_PROVIDER_PRIORITY_USER + 10)
        self.style_manager = Adw.StyleManager.get_default()
        self.style_manager.connect("notify::dark", lambda *_a: self.apply())
        settings.connect("changed", self._on_setting)
        self.apply()

    def _on_setting(self, _settings, key):
        if key in ("theme", "color_scheme", "window_buttons", "window_controls") or key.startswith("custom_"):
            self.apply()

    def apply(self):
        scheme = {"light": Adw.ColorScheme.FORCE_LIGHT, "dark": Adw.ColorScheme.FORCE_DARK}.get(
            self.settings.get("color_scheme", "auto"), Adw.ColorScheme.DEFAULT)
        if self.style_manager.get_color_scheme() != scheme:
            self.style_manager.set_color_scheme(scheme)
        forced = self.settings.get("color_scheme", "auto")
        dark = forced == "dark" if forced in ("light", "dark") else self.style_manager.get_dark()
        values = resolve(self.settings, dark)
        buttons = resolve_buttons(self.settings)
        self.provider.load_from_string(build_css(values, buttons=buttons, dark=dark))
        layout = decoration_layout(self.settings)
        gtk_settings = Gtk.Settings.get_default()
        if gtk_settings is not None:
            if layout is None:
                gtk_settings.reset_property("gtk-decoration-layout")
            else:
                gtk_settings.set_property("gtk-decoration-layout", layout)


def draw_preview(cr, width, height, name, dark, buttons_override="theme", controls_override="theme"):
    """Tiny window mock-up used by the theme picker."""
    theme = THEMES.get(name, {})
    if "accent" in theme:
        colors = theme["dark" if dark else "light"]
        accent, sidebar, content = theme["accent"], colors["sidebar"], colors["content"]
        buttons = theme["buttons"]
        controls = theme.get("controls", "right")
    else:
        sidebar, content = ("#2e2e32", "#242428") if dark else ("#ebebed", "#fafafb")
        accent = "#3584e4" if name == "system" else "#8e44ad"
        buttons = "system" if name == "system" else "gnome"
        controls = "right"
    if buttons_override and buttons_override != "theme":
        buttons = buttons_override
    if controls_override and controls_override != "theme":
        controls = controls_override

    def rgb(color):
        rgba = Gdk.RGBA()
        rgba.parse(color)
        return rgba.red, rgba.green, rgba.blue

    radius = 8
    cr.new_sub_path()
    cr.arc(width - radius, radius, radius, -1.5708, 0)
    cr.arc(width - radius, height - radius, radius, 0, 1.5708)
    cr.arc(radius, height - radius, radius, 1.5708, 3.1416)
    cr.arc(radius, radius, radius, 3.1416, 4.7124)
    cr.close_path()
    cr.clip()
    cr.set_source_rgb(*rgb(content))
    cr.paint()
    cr.set_source_rgb(*rgb(sidebar))
    cr.rectangle(0, 0, width * 0.32, height)
    cr.fill()
    # sidebar rows
    for index in range(4):
        cr.set_source_rgb(*rgb(accent if index == 1 else ("#5a5a5e" if dark else "#c5c5c8")))
        cr.rectangle(width * 0.05, height * (0.30 + index * 0.14), width * 0.20, height * 0.06)
        cr.fill()
    # file icons
    for index in range(6):
        x = width * (0.40 + (index % 3) * 0.19)
        y = height * (0.30 + (index // 3) * 0.32)
        cr.set_source_rgb(*rgb(accent if index == 0 else ("#6b8fb8" if index % 2 else "#9bb7d6")))
        cr.rectangle(x, y, width * 0.12, height * 0.16)
        cr.fill()
    # window buttons
    left = controls == "left"
    if buttons == "traffic":
        colors_dots = ("#ff5f57", "#febc2e", "#28c840")
        for index, color in enumerate(colors_dots):
            x = (10 + index * 11) if left else (width - 32 + index * 11)
            cr.set_source_rgb(*rgb(color))
            cr.arc(x, 10, 4, 0, 6.2832)
            cr.fill()
    elif buttons == "windows":
        cr.set_source_rgb(*rgb("#ffffff" if dark else "#333333"))
        cr.set_line_width(1.2)
        for index in range(3):
            x = (12 + index * 13) if left else (width - 12 - index * 13)
            cr.move_to(x - 3.5, 10)
            cr.line_to(x + 3.5, 10)
            cr.stroke()
    elif buttons == "breeze":
        for index in range(3):
            x = (10 + index * 11) if left else (width - 10 - index * 11)
            cr.set_source_rgb(*rgb("#da4453" if index == 0 else ("#b0b5ba" if dark else "#555b62")))
            cr.arc(x, 10, 3.2, 0, 6.2832)
            cr.fill()
    elif buttons == "gnome":
        cr.set_source_rgb(*rgb("#9a9a9e" if dark else "#7a7a7e"))
        for index in range(3):
            x = (10 + index * 11) if left else (width - 10 - index * 11)
            cr.arc(x, 10, 3.5, 0, 6.2832)
            cr.fill()
    else:
        cr.set_source_rgb(*rgb("#888888"))
        cr.arc(12 if left else width - 12, 10, 4, 0, 6.2832)
        cr.fill()
