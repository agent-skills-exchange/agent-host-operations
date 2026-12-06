#!/usr/bin/python3
"""Literal, compact review of an already validated proposal; never signs or executes."""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo


LEVELS = {
    "yellow": ("YELLOW — bounded change", "#705000", "#fff3c4"),
    "red": ("RED — high impact", "#8c1515", "#ffe0e0"),
}
MAX_BRIEF_WORDS = 180
MAX_PROPOSAL_BYTES = 2 * 1024 * 1024


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def literal(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"missing {field}")
    if any(ord(char) < 32 and char not in "\n\t" for char in value):
        raise ValueError(f"control character in {field}")
    if any(char in value for char in "\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"):
        raise ValueError(f"bidirectional override in {field}")
    return value.strip()


def load_view(path, expected_sha256):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValueError("proposal must be a regular non-symlink file")
    with path.open("rb") as source:
        raw = source.read(MAX_PROPOSAL_BYTES + 1)
    if len(raw) > MAX_PROPOSAL_BYTES:
        raise ValueError("proposal exceeds presentation limit")
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise ValueError("proposal snapshot changed")
    body = json.loads(raw, object_pairs_hook=unique_object)
    if not isinstance(body, dict):
        raise ValueError("proposal must be an object")
    authority = body.get("authority")
    presentation = body.get("presentation", {})
    if not isinstance(authority, dict) or not isinstance(presentation, dict):
        raise ValueError("invalid authority or presentation")
    level = presentation.get("risk_level", "red")
    if not isinstance(level, str) or level not in LEVELS:
        raise ValueError("a fresh approval must be yellow or red")
    action = literal(body.get("action"), "action")
    scope = literal(authority.get("task_scope"), "task scope")
    expires = datetime.fromisoformat(literal(authority.get("expires_at"), "expiry").replace("Z", "+00:00"))
    if expires.tzinfo is None:
        raise ValueError("expiry must include a timezone")
    risks = body.get("risks")
    exclusions = body.get("excluded_actions", [])
    if not isinstance(risks, list) or not 1 <= len(risks) <= 3:
        raise ValueError("show one to three specific risks")
    if not isinstance(exclusions, list):
        raise ValueError("exclusions must be a list")
    risks = [literal(value, "risk") for value in risks]
    exclusions = [literal(value, "exclusion") for value in exclusions]
    local_expiry = expires.astimezone(ZoneInfo("Europe/London")).strftime("%d %b %Y, %H:%M:%S %Z")
    sections = [action, scope, "Until " + local_expiry,
                "Risks\n" + "\n".join("• " + item for item in risks)]
    if exclusions:
        sections.append("Not included\n" + "\n".join("• " + item for item in exclusions))
    brief = "\n\n".join(sections)
    if len(brief.split()) > MAX_BRIEF_WORDS or len(brief) > 1600 or brief.count("\n") > 24:
        raise ValueError("approval brief too long; rewrite the unsigned proposal, do not hide scope")
    return {"level": level, "brief": brief, "raw": raw.decode("utf-8"), "sha256": expected_sha256}


def show(view, preview=False):
    import gi
    gi.require_version("Gtk", "3.0")
    gi.require_version("Gdk", "3.0")
    from gi.repository import Gdk, Gtk, Pango

    if not Gtk.init_check()[0]:
        raise ValueError("approval display unavailable")
    title, foreground, background = LEVELS[view["level"]]
    dialog = Gtk.Dialog(title="Preview — no approval" if preview else "Approve project work")
    dialog.set_default_size(740, -1)
    dialog.set_border_width(16)
    dialog.add_button("Close" if preview else "Cancel", Gtk.ResponseType.CANCEL)
    if not preview:
        approve_button = dialog.add_button("Approve and touch YubiKey", Gtk.ResponseType.OK)
    dialog.set_default_response(Gtk.ResponseType.CANCEL if preview else Gtk.ResponseType.OK)
    content = dialog.get_content_area()
    content.set_spacing(12)
    banner = Gtk.Label(label=title)
    banner.set_name("approval-severity")
    banner.set_xalign(0)
    provider = Gtk.CssProvider()
    provider.load_from_data(("#approval-severity { color: " + foreground + "; background-color: " + background +
                             "; padding: 12px; font-weight: bold; font-size: 18px; }").encode())
    banner.get_style_context().add_provider(provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    content.pack_start(banner, False, False, 0)
    brief = Gtk.Label()
    brief.set_text(view["brief"])
    brief.set_xalign(0)
    brief.set_line_wrap(True)
    brief.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
    brief.set_max_width_chars(90)
    brief.set_selectable(True)
    content.pack_start(brief, False, False, 0)
    details = Gtk.Expander(label="Details — complete signed proposal")
    scroll = Gtk.ScrolledWindow()
    scroll.set_size_request(-1, 220)
    text = Gtk.TextView()
    text.set_editable(False)
    text.set_cursor_visible(False)
    text.set_monospace(True)
    text.get_buffer().set_text(view["raw"])
    scroll.add(text)
    details.add(scroll)
    content.pack_start(details, True, True, 0)
    dialog.show_all()
    if not preview:
        approve_button.grab_focus()
    display = Gdk.Display.get_default()
    if display is None:
        dialog.destroy()
        raise ValueError("approval screen unavailable")
    monitor = display.get_monitor_at_window(dialog.get_window())
    if monitor is None:
        dialog.destroy()
        raise ValueError("approval monitor unavailable")
    area = monitor.get_workarea()
    size = dialog.get_preferred_size()[1]
    if size.height > area.height - 40 or size.width > area.width - 40:
        dialog.destroy()
        raise ValueError("brief does not fit this screen; shorten the unsigned proposal")
    response = dialog.run()
    dialog.destroy()
    return 0 if response == Gtk.ResponseType.OK and not preview else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proposal")
    parser.add_argument("--sha256", required=True)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    try:
        view = load_view(args.proposal, args.sha256)
        if args.check:
            print(LEVELS[view["level"]][0] + "\n\n" + view["brief"])
            return 0
        result = show(view, args.preview)
        if result == 0:
            load_view(args.proposal, args.sha256)
        return result
    except (ValueError, OSError, ImportError, KeyError) as error:
        print("approval view: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
