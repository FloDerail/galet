"""Back up and restore Galet's configuration in a single JSON file.

Contents: settings, tag definitions, tags of files and folders, folder colours,
sidebar favourites, AI photo descriptions and server cards. API keys and server
passwords are never included (they stay in the system keyring). Paths are adapted
when the home folder differs (another computer or user name).

A backup can be encrypted with a password (GnuPG, AES-256): the file is then an
OpenPGP message instead of JSON.
"""

import json
import os
import time
from pathlib import Path

from gi.repository import Gio, GLib

from . import __version__

FORMAT = "galet-backup"
FORMAT_VERSION = 2
SECTIONS = ("settings", "tags", "file_tags", "folder_colors", "bookmarks", "photo_descriptions", "servers", "mounts")
SKIPPED_SETTINGS = ("window_size",)
BOOKMARKS = Path(GLib.get_user_config_dir()) / "gtk-3.0" / "bookmarks"


class BackupError(Exception):
    pass


class PasswordNeeded(BackupError):
    """The backup is encrypted (or the password was wrong)."""


def default_file_name(encrypted=False):
    return time.strftime("Galet-sauvegarde-%Y-%m-%d.json") + (".gpg" if encrypted else "")


# ------------------------------------------------------------------ export

def _read_bookmarks():
    try:
        return [line for line in BOOKMARKS.read_text(encoding="utf-8").splitlines() if line.strip()]
    except OSError:
        return []


def collect(app, sections=SECTIONS):
    """Gather the selected sections into a dict ready to be saved."""
    from . import folders
    from .photoindex import PHOTO_INDEX

    data = {"format": FORMAT, "version": FORMAT_VERSION, "galet": __version__,
            "created": time.strftime("%Y-%m-%dT%H:%M:%S"), "home": GLib.get_home_dir()}
    tagstore = app.tagstore
    if "settings" in sections:
        data["settings"] = {k: v for k, v in app.settings.data.items() if k not in SKIPPED_SETTINGS}
    if "tags" in sections:
        data["tags"] = [dict(t) for t in tagstore.tags]
    if "file_tags" in sections:
        file_tags = {}
        for path in list(tagstore._index):
            if os.path.lexists(path):
                tags = tagstore.read(path)
                if tags:
                    file_tags[path] = tags
        data["file_tags"] = file_tags
    if "folder_colors" in sections:
        data["folder_colors"] = folders.all_colored()
    if "bookmarks" in sections:
        data["bookmarks"] = _read_bookmarks()
    if "photo_descriptions" in sections:
        PHOTO_INDEX.count()  # loads the index
        with PHOTO_INDEX._lock:
            data["photo_descriptions"] = dict(PHOTO_INDEX._entries or {})
    if "servers" in sections:
        from . import vault
        exported = vault.get(app.settings).export()
        data["servers"] = exported["servers"]
        data["recent_servers"] = exported.get("recent", [])
    if "mounts" in sections:
        data["mounts"] = _collect_mounts()
    return data


def _collect_mounts():
    """Liste des volumes et montures actuels (disques externes, clés USB, lecteurs réseau).

    On sauvegarde le nom, l'URI de la racine et le type (réseau vs local) pour pouvoir
    les ré-afficher dans la barre latérale après une restauration sur une autre machine.
    """
    mounts = []
    try:
        monitor = Gio.VolumeMonitor.get()
        for mount in monitor.get_mounts():
            if mount.is_shadowed():
                continue
            root = mount.get_root()
            if root is None:
                continue
            uri = root.get_uri()
            scheme = root.get_uri_scheme()
            mounts.append({
                "name": mount.get_name(),
                "uri": uri,
                "scheme": scheme,
                "network": scheme not in ("file", "trash", "recent"),
                "can_unmount": mount.can_unmount(),
            })
        # Volumes non encore montés (clés USB insérées mais pas ouvertes)
        for volume in monitor.get_volumes():
            if volume.get_mount() is not None or not volume.can_mount():
                continue
            root = volume.get_activation_root()
            drive = volume.get_drive()
            if root is None and not (drive is not None and drive.is_removable()):
                continue
            mounts.append({
                "name": volume.get_name(),
                "uri": root.get_uri() if root else "",
                "scheme": root.get_uri_scheme() if root else "",
                "network": False,
                "can_unmount": False,
                "volume_only": True,
            })
    except Exception:
        pass
    return mounts


def summary(data):
    """Counts shown before importing."""
    return {
        "settings": len(data.get("settings", {})),
        "tags": len(data.get("tags", [])),
        "file_tags": len(data.get("file_tags", {})),
        "folder_colors": len(data.get("folder_colors", {})),
        "bookmarks": len(data.get("bookmarks", [])),
        "photo_descriptions": len(data.get("photo_descriptions", {})),
        "servers": len(data.get("servers", [])) + len(data.get("recent_servers", [])),
        "mounts": len(data.get("mounts", [])),
    }


def write(path, data, password=None):
    raw = json.dumps(data, ensure_ascii=False, indent=1).encode("utf-8")
    if password:
        from . import vault
        try:
            raw = vault.encrypt(raw, password, strong=True)
        except vault.VaultError as err:
            raise BackupError(str(err)) from err
    tmp = path + ".tmp"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(raw)
    os.replace(tmp, path)


def is_encrypted(path):
    from . import vault
    try:
        with open(path, "rb") as handle:
            return vault.is_encrypted(handle.read(64))
    except OSError:
        return False


def read(path, password=None):
    from . import vault
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as err:
        raise BackupError(str(err)) from err
    if vault.is_encrypted(raw):
        if not password:
            raise PasswordNeeded("password needed")
        try:
            raw = vault.decrypt(raw, password)
        except vault.VaultError as err:
            raise PasswordNeeded(str(err)) from err
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as err:
        raise BackupError(str(err)) from err
    if not isinstance(data, dict) or data.get("format") != FORMAT:
        raise BackupError("not a Galet backup file")
    if data.get("version", 0) > FORMAT_VERSION:
        raise BackupError("this backup was made by a newer version of Galet")
    return data


# ----------------------------------------------------------------- restore

def _remapper(data):
    old, new = data.get("home") or "", GLib.get_home_dir()

    def remap(path):
        if old and old != new and (path == old or path.startswith(old.rstrip("/") + "/")):
            return new + path[len(old):]
        return path

    def remap_uri(line):
        uri, sep, label = line.partition(" ")
        if uri.startswith("file://"):
            local = Gio.File.new_for_uri(uri).get_path()
            if local:
                uri = Gio.File.new_for_path(remap(local)).get_uri()
        return uri + sep + label

    return remap, remap_uri


def restore(app, data, sections=SECTIONS):
    """Apply a backup. Settings are replaced; tags, colours, favourites are merged."""
    from . import folders
    from .photoindex import PHOTO_INDEX

    remap, remap_uri = _remapper(data)
    report = {name: 0 for name in SECTIONS}
    tagstore = app.tagstore

    if "settings" in sections:
        for key, value in data.get("settings", {}).items():
            if key not in SKIPPED_SETTINGS:
                app.settings.set(key, value)
                report["settings"] += 1
    if "tags" in sections:
        for tag in data.get("tags", []):
            name, color = str(tag.get("name", "")).strip(), tag.get("color")
            if not name:
                continue
            if any(t["name"] == name for t in tagstore.tags):
                if color and tagstore.color_of(name) != color:
                    tagstore.set_color(name, color)
            else:
                tagstore.add_tag(name, color)
            report["tags"] += 1
    if "file_tags" in sections:
        for path, tags in data.get("file_tags", {}).items():
            path = remap(path)
            if not os.path.lexists(path):
                continue
            current = tagstore.read(path)
            merged = current + [t for t in tags if t not in current]
            if merged != current:
                try:
                    tagstore.write(path, merged)
                except OSError:
                    continue
            report["file_tags"] += 1
    if "folder_colors" in sections:
        for path, color in data.get("folder_colors", {}).items():
            path = remap(path)
            if os.path.isdir(path):
                try:
                    folders.set_color(Gio.File.new_for_path(path), color)
                    report["folder_colors"] += 1
                except GLib.Error:
                    pass
    if "bookmarks" in sections:
        lines = _read_bookmarks()
        existing = {line.split(" ", 1)[0] for line in lines}
        for line in data.get("bookmarks", []):
            line = remap_uri(line)
            if line.split(" ", 1)[0] not in existing:
                lines.append(line)
                existing.add(line.split(" ", 1)[0])
                report["bookmarks"] += 1
        BOOKMARKS.parent.mkdir(parents=True, exist_ok=True)
        BOOKMARKS.write_text("".join(line + "\n" for line in lines), encoding="utf-8")
    if "photo_descriptions" in sections:
        for path, entry in data.get("photo_descriptions", {}).items():
            path = remap(path)
            if os.path.exists(path) and isinstance(entry, dict):
                PHOTO_INDEX.count()
                with PHOTO_INDEX._lock:
                    PHOTO_INDEX._entries[path] = entry
                    PHOTO_INDEX._folded[path] = PHOTO_INDEX._fold_entry(entry)
                report["photo_descriptions"] += 1
        PHOTO_INDEX.save()
    if "servers" in sections and data.get("servers"):
        from . import vault
        report["servers"] = vault.get(app.settings).merge(data["servers"])
    if "servers" in sections and data.get("recent_servers"):
        from . import vault, servers
        recent = [u for u in data["recent_servers"] if isinstance(u, str)]
        for uri in recent:
            servers.remember_recent(app.settings, uri)
        report["servers"] += len(recent)
    if "mounts" in sections:
        # Les montures sont recréées sous forme de favoris GTK (bookmarks) pour les
        # montures réseau, et simplement notées pour les volumes physiques.
        remap_mount, _ = _remapper(data)
        lines = _read_bookmarks()
        existing = {line.split(" ", 1)[0] for line in lines}
        count = 0
        for mount in data.get("mounts", []):
            uri = mount.get("uri", "")
            if not uri or mount.get("volume_only"):
                continue
            name = mount.get("name", "")
            line = uri + (" " + name if name else "")
            if uri not in existing:
                lines.append(line)
                existing.add(uri)
                count += 1
        if count:
            BOOKMARKS.parent.mkdir(parents=True, exist_ok=True)
            BOOKMARKS.write_text("".join(l + "\n" for l in lines), encoding="utf-8")
        report["mounts"] = count
    tagstore.flush()
    return report
