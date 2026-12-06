from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from approval_presentation import LEVELS, load_view, show


class PresentationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="approval-view-test-")
        self.path = Path(self.directory.name) / "proposal.json"
        self.body = {
            "action": "Update the named development project",
            "authority": {"task_scope": "Briar edits and tests project X on builder Y. Publish the requested branch only.",
                          "expires_at": "2026-10-27T20:00:00Z"},
            "risks": ["Changes the named development branch."],
            "excluded_actions": ["No production, credentials or trust-policy changes."],
            "presentation": {"risk_level": "yellow"},
        }

    def tearDown(self):
        self.directory.cleanup()

    def view(self):
        raw = (json.dumps(self.body, ensure_ascii=False) + "\n").encode()
        self.path.write_bytes(raw)
        return load_view(self.path, hashlib.sha256(raw).hexdigest())

    def test_compact_literal_brief_and_complete_details(self):
        self.body["risks"] = ["A < B & literal <b>tags</b> stay text."]
        view = self.view()
        self.assertIn("<b>tags</b>", view["brief"])
        self.assertEqual(json.loads(view["raw"]), self.body)
        self.assertIn("GMT", view["brief"])
        self.assertEqual(view["level"], "yellow")

    def test_default_is_red_not_automatic_safe_classification(self):
        del self.body["presentation"]
        self.assertEqual(self.view()["level"], "red")

    def test_green_or_unknown_fresh_approval_is_rejected(self):
        for level in ("green", "blue", None, [], {}):
            with self.subTest(level=level):
                self.body["presentation"]["risk_level"] = level
                with self.assertRaises(ValueError):
                    self.view()

    def test_oversized_brief_is_not_truncated(self):
        self.body["authority"]["task_scope"] = "scope " * 200
        with self.assertRaisesRegex(ValueError, "too long"):
            self.view()

    def test_all_exclusions_remain_visible(self):
        self.body["excluded_actions"] = ["Limit " + str(n) for n in range(9)]
        self.assertIn("Limit 8", self.view()["brief"])

    def test_limits_risk_count(self):
        for risks in ([], ["risk"] * 4, "not a list"):
            self.body["risks"] = risks
            with self.assertRaises(ValueError):
                self.view()

    def test_snapshot_drift_is_rejected(self):
        self.view()
        with self.assertRaisesRegex(ValueError, "snapshot changed"):
            load_view(self.path, "0" * 64)

    def test_symlink_rejected(self):
        self.view()
        alias = self.path.with_name("alias.json")
        alias.symlink_to(self.path)
        with self.assertRaisesRegex(ValueError, "non-symlink"):
            load_view(alias, hashlib.sha256(self.path.read_bytes()).hexdigest())

    def test_duplicate_fields_rejected(self):
        raw = b'{"action":"first","action":"second"}'
        self.path.write_bytes(raw)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            load_view(self.path, hashlib.sha256(raw).hexdigest())

    def test_control_characters_and_bidi_rejected(self):
        for unsafe in ("scope\x00hidden", "scope\u202ehidden"):
            self.body["authority"]["task_scope"] = unsafe
            with self.assertRaises(ValueError):
                self.view()

    def test_timezone_required(self):
        self.body["authority"]["expires_at"] = "2026-10-27T20:00:00"
        with self.assertRaisesRegex(ValueError, "timezone"):
            self.view()

    def test_renderer_uses_literal_widgets_and_static_css(self):
        source = Path(__file__).with_name("approval_presentation.py").read_text()
        self.assertNotIn("set_markup", source)
        self.assertNotIn("subprocess", source)
        self.assertIn('gi.require_version("Gdk", "3.0")', source)
        self.assertIn('brief.set_text(view["brief"])', source)
        self.assertIn('text.get_buffer().set_text(view["raw"])', source)
        self.assertIn('if preview', source)
        self.assertNotEqual(LEVELS["red"][1:], LEVELS["yellow"][1:])


class GtkPresentationTests(unittest.TestCase):
    setUp = PresentationTests.setUp
    tearDown = PresentationTests.tearDown
    view = PresentationTests.view

    def exercise(self, *, preview, approve, level, interaction="response"):
        import gi
        gi.require_version("Gtk", "3.0")
        from gi.repository import GLib, Gtk
        if not Gtk.init_check()[0]:
            self.skipTest("GTK display unavailable; use xvfb-run")
        self.body["presentation"]["risk_level"] = level
        self.body["risks"] = ["A < B & literal <b>tags</b> stay text."]
        view = self.view()
        observed = []

        def respond():
            try:
                dialog = next(w for w in Gtk.Window.list_toplevels() if isinstance(w, Gtk.Dialog))
                children = dialog.get_content_area().get_children()
                self.assertEqual(children[0].get_text(), LEVELS[level][0])
                self.assertIn("<b>tags</b>", children[1].get_text())
                self.assertFalse(children[1].get_use_markup())
                self.assertEqual(dialog.get_widget_for_response(Gtk.ResponseType.OK) is None, preview)
                expected_default = Gtk.ResponseType.CANCEL if preview else Gtk.ResponseType.OK
                self.assertIs(dialog.get_default_widget(), dialog.get_widget_for_response(expected_default))
                if not preview:
                    self.assertIs(dialog.get_focus(), dialog.get_widget_for_response(Gtk.ResponseType.OK))
                colour = children[0].get_style_context().get_color(Gtk.StateFlags.NORMAL)
                self.assertGreater(colour.red, colour.blue)
                observed.append(True)
            finally:
                for window in Gtk.Window.list_toplevels():
                    if isinstance(window, Gtk.Dialog):
                        if interaction == "enter":
                            window.emit("activate-default")
                        elif interaction == "escape":
                            window.emit("close")
                        elif interaction == "close":
                            window.response(Gtk.ResponseType.DELETE_EVENT)
                        else:
                            window.response(Gtk.ResponseType.OK if approve else Gtk.ResponseType.CANCEL)
            return False

        GLib.idle_add(respond)
        result = show(view, preview)
        self.assertEqual(observed, [True])
        self.assertEqual(result, 0 if approve and not preview else 1)

    def test_real_gtk_yellow_review(self):
        self.exercise(preview=False, approve=True, level="yellow")

    def test_real_gtk_red_cancel(self):
        self.exercise(preview=False, approve=False, level="red")

    def test_real_gtk_preview_cannot_approve(self):
        self.exercise(preview=True, approve=True, level="red")

    def test_real_gtk_enter_approves(self):
        self.exercise(preview=False, approve=True, level="red", interaction="enter")

    def test_real_gtk_escape_refuses(self):
        self.exercise(preview=False, approve=False, level="red", interaction="escape")

    def test_real_gtk_close_refuses(self):
        self.exercise(preview=False, approve=False, level="red", interaction="close")

    def test_real_gtk_preview_enter_refuses(self):
        self.exercise(preview=True, approve=False, level="red", interaction="enter")


if __name__ == "__main__":
    unittest.main()
