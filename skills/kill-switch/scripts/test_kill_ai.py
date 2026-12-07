#!/usr/bin/env python3
"""Keep the trip's process selection narrow and safe across PID reuse."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest import mock

SCRIPT = Path(__file__).with_name("kill_ai.py")
SPEC = importlib.util.spec_from_file_location("kill_ai", SCRIPT)
assert SPEC and SPEC.loader
kill_ai = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(kill_ai)


class KillAiTests(unittest.TestCase):
    def test_images_are_pinned_not_argv_substrings(self):
        with mock.patch.object(kill_ai.Path, "home", return_value=Path("/home/test")):
            self.assertTrue(kill_ai._cursor_image("/usr/share/cursor/cursor"))
            self.assertTrue(kill_ai._cursor_image(
                "/home/test/.config/Cursor/User/globalStorage/anysphere.cursor-agent-worker/agent-cli/.local/share/cursor-agent/versions/v1/node"
            ))
            self.assertFalse(kill_ai._cursor_image("/usr/bin/python3"))
            self.assertFalse(kill_ai._cursor_image("/tmp/cursor-agent"))
            self.assertFalse(kill_ai._cursor_image("/usr/share/cursor/cursor (deleted)"))

    def test_collection_ignores_unrelated_and_zombie_processes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for pid, image, state in (
                (3000001, "/usr/share/cursor/cursor", "S"),
                (3000002, "/usr/bin/python3", "S"),
                (3000003, "/usr/share/cursor/cursor", "Z"),
            ):
                proc = root / str(pid)
                proc.mkdir()
                (proc / "exe").symlink_to(image)
                (proc / "stat").write_text(f"{pid} (cursor helper) {state} 1 1\n", encoding="ascii")
            with mock.patch.object(kill_ai, "PROC", root):
                self.assertEqual(kill_ai.collect_ai_pids(), {3000001})

    def test_recheck_skips_reused_pid_before_signal(self):
        with mock.patch.object(kill_ai, "collect_ai_pids", return_value={3000001}), \
                mock.patch.object(kill_ai, "_live_cursor_pid", return_value=False), \
                mock.patch.object(kill_ai.os, "kill") as send:
            kill_ai.cease_ai(term_wait_sec=0)
            send.assert_not_called()


if __name__ == "__main__":
    unittest.main()
