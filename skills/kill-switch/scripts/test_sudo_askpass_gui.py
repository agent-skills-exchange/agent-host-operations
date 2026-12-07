#!/usr/bin/env python3
"""Isolated regressions for the graphical sudo wrapper; never invoke real sudo."""

from __future__ import annotations

import os
from pathlib import Path
import signal
import subprocess
import tempfile
import time
import unittest


WRAPPER = Path(__file__).with_name("sudo-askpass-gui.sh")


def fixture_environment() -> dict[str, str]:
    """Never pass workstation secrets, shell startup hooks or sudo overrides to fixtures."""
    return {"PATH": "/usr/bin:/bin", "HOME": "/nonexistent", "LANG": "C.UTF-8"}


class SudoGuiTests(unittest.TestCase):
    def test_fixture_environment_is_minimal_and_does_not_inherit(self) -> None:
        env = fixture_environment()
        self.assertEqual(env, {"PATH": "/usr/bin:/bin", "HOME": "/nonexistent", "LANG": "C.UTF-8"})
        env["BASH_ENV"] = "fixture-only"
        self.assertNotIn("BASH_ENV", fixture_environment())
    def test_quoted_args_and_newlines_survive_pty(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            bin_dir = Path(temporary)
            for name, body in {
                "sudo": (
                    "case \"${1:-} ${2:-}\" in\n"
                    "  '-n -v') exit 1 ;;\n"
                    "  '-v ') exit 0 ;;\n"
                    "  '-n --') printf '%s' \"${4:-}\"; exit 0 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": "read -r progress; [[ $progress == 100 ]]\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            payload = 'a"b;$(exit 99)\nsecond'
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true", payload], env=env,
                capture_output=True, timeout=5,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, payload.encode("utf-8"))

    def test_cancel_after_auth_before_proceed_never_runs_target(self) -> None:
        self._assert_dialog_exit_after_auth_never_runs_target(1)

    def test_clean_dialog_close_after_auth_never_runs_target(self) -> None:
        self._assert_dialog_exit_after_auth_never_runs_target(0)

    def _assert_dialog_exit_after_auth_never_runs_target(self, dialog_exit: int) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            target_file = root / "target-ran"
            auth_file = root / "auth-done"
            for name, body in {
                "sudo": (
                    "case \"${1:-} ${2:-}\" in\n"
                    "  '-n -v') exit 1 ;;\n"
                    "  '-v ') : >\"$SUDO_TEST_AUTH_FILE\"; exit 0 ;;\n"
                    "  '-n --') : >\"$SUDO_TEST_TARGET_FILE\"; exit 0 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": f"until [[ -e \"$SUDO_TEST_AUTH_FILE\" ]]; do sleep 0.01; done\nsleep 0.02; exit {dialog_exit}\n",
                "ps": "if [[ \"${1:-}\" == -o && \"${2:-}\" == stat= ]]; then sleep 0.1; fi\nexec /usr/bin/ps \"$@\"\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_TARGET_FILE"] = str(target_file)
            env["SUDO_TEST_AUTH_FILE"] = str(auth_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("cancelled or dialog closed", result.stderr)
            self.assertTrue(auth_file.exists(), "authentication never completed")
            self.assertFalse(target_file.exists(), "cancelled command started")

    def test_external_term_cleans_up_fingerprint_session(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            pid_file = root / "sudo.pid"
            for name, body in {
                "sudo": (
                    "case \"${1:-}\" in\n"
                    "  -n) exit 1 ;;\n"
                    "  -v) printf '%s\\n' \"$$\" >\"$SUDO_TEST_PID_FILE\"; exec sleep 30 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": "exec sleep 30 >/dev/null\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_PID_FILE"] = str(pid_file)
            proc = subprocess.Popen(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            )
            try:
                for _ in range(50):
                    if pid_file.exists():
                        break
                    time.sleep(0.02)
                self.assertTrue(pid_file.exists(), "fake sudo never started")
                proc.send_signal(signal.SIGTERM)
                proc.communicate(timeout=5)
                self.assertEqual(proc.returncode, 143)
                with self.assertRaises(ProcessLookupError):
                    os.kill(int(pid_file.read_text(encoding="utf-8").strip()), 0)
            finally:
                if proc.poll() is None:
                    proc.kill()
                    proc.communicate(timeout=5)

    def test_leading_zero_timeout_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            bin_dir = Path(temporary)
            for name, body in {"sudo": "exit 1\n", "zenity": "exit 0\n"}.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_GUI_FINGERPRINT_TIMEOUT"] = "08"
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("must be 1-300 seconds", result.stderr)

    def test_cancel_cleans_up_when_ps_fails_at_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            pid_file = root / "sudo.pid"
            for name, body in {
                "sudo": (
                    "case \"${1:-}\" in\n"
                    "  -n) exit 1 ;;\n"
                    "  -v) printf '%s\\n' \"$$\" >\"$SUDO_TEST_PID_FILE\"; exec sleep 30 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": "sleep 0.5; exit 1\n",
                "ps": "exit 1\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_PID_FILE"] = str(pid_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("cancelled or dialog closed", result.stderr)
            self.assertTrue(pid_file.exists())
            with self.assertRaises(ProcessLookupError):
                os.kill(int(pid_file.read_text(encoding="utf-8").strip()), 0)

    def test_dialog_stall_after_auth_times_out_without_running_target(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            target_file = root / "target-ran"
            for name, body in {
                "sudo": (
                    "case \"${1:-} ${2:-}\" in\n"
                    "  '-n -v') exit 1 ;;\n"
                    "  '-v ') exit 0 ;;\n"
                    "  '-n --') : >\"$SUDO_TEST_TARGET_FILE\"; exit 0 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": "read -r progress; [[ $progress == 100 ]] || exit 1; exec sleep 30\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_GUI_FINGERPRINT_TIMEOUT"] = "1"
            env["SUDO_TEST_TARGET_FILE"] = str(target_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("dialog timed out after authentication", result.stderr)
            self.assertFalse(target_file.exists())

    def test_password_dialog_names_target_without_logging_it(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            dialog_file = root / "dialog"
            for name, body in {
                "sudo": (
                    "if [[ \"${1:-}\" == -n ]]; then exit 1; fi\n"
                    "if [[ \"${1:-}\" == -A ]]; then\n"
                    "  \"$SUDO_ASKPASS\" >/dev/null; exit $?\n"
                    "fi\nexit 2\n"
                ),
                "zenity": (
                    "printf '%s\\n' \"$@\" >\"$SUDO_TEST_DIALOG_FILE\"\n"
                    "printf 'password\\n'\n"
                ),
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_GUI_METHOD"] = "password"
            env["SUDO_TEST_DIALOG_FILE"] = str(dialog_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true", "--reason", "example"],
                env=env, capture_output=True, text=True, timeout=5,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            dialog = dialog_file.read_text(encoding="utf-8")
            self.assertIn("--entry", dialog)
            self.assertIn("--hide-text", dialog)
            self.assertIn("/bin/true --reason example", dialog)
            self.assertNotIn("/bin/true", result.stderr)

    def test_non_tty_cache_runs_target_without_gui(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            output_file = root / "output"
            fake_sudo = bin_dir / "sudo"
            fake_sudo.write_text(
                "#!/usr/bin/env bash\n"
                "if [[ \"${1:-}\" == -n && \"${2:-}\" == -v ]]; then exit 0; fi\n"
                "if [[ \"${1:-}\" == -n && \"${2:-}\" == -- ]]; then\n"
                "  shift 2; exec \"$@\"\n"
                "fi\n"
                "exit 2\n",
                encoding="utf-8",
            )
            fake_sudo.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env.pop("DISPLAY", None)
            env.pop("WAYLAND_DISPLAY", None)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/usr/bin/touch", str(output_file)],
                env=env, capture_output=True, text=True, timeout=5,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(output_file.exists())

    def test_nopasswd_true_does_not_skip_authentication(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            log_file = root / "sudo.log"
            for name, body in {
                "sudo": (
                    "printf '%s\\n' \"$*\" >>\"$SUDO_TEST_LOG_FILE\"\n"
                    "[[ \"$*\" == '-n true' ]] && exit 0\n"
                    "exit 1\n"
                ),
                "zenity": "exec sleep 30 >/dev/null\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_LOG_FILE"] = str(log_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("fingerprint sudo failed", result.stderr)
            self.assertEqual(log_file.read_text(encoding="utf-8").splitlines(), ["-n -v", "-v"])

    def test_cancel_waits_for_delayed_setsid_child(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            pid_file = root / "sudo.pid"
            for name, body in {
                "sudo": (
                    "case \"${1:-}\" in\n"
                    "  -n) exit 1 ;;\n"
                    "  -v) printf '%s\\n' \"$$\" >\"$SUDO_TEST_PID_FILE\"; exec sleep 30 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": "sleep 0.1; exit 1\n",
                "setsid": "bash -c 'sleep 0.25; exec /usr/bin/setsid -w \"$@\"' _ \"$@\" &\nwait \"$!\"\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_PID_FILE"] = str(pid_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("cancelled or dialog closed", result.stderr)
            self.assertTrue(pid_file.exists(), "delayed setsid child never started")
            pid = int(pid_file.read_text(encoding="utf-8").strip())
            with self.assertRaises(ProcessLookupError):
                os.kill(pid, 0)

    def test_fingerprint_runs_target_in_same_pty(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            tty_file = root / "tty"
            log_file = root / "log"
            dialog_file = root / "dialog"
            output_file = root / "output"
            fake_sudo = bin_dir / "sudo"
            fake_sudo.write_text(
                "#!/usr/bin/env bash\n"
                "printf '%s\\n' \"$*\" >>\"$SUDO_TEST_LOG_FILE\"\n"
                "case \"${1:-}\" in\n"
                "  -n)\n"
                "    if [[ \"${2:-}\" == true ]]; then exit 1; fi\n"
                "    [[ \"${2:-}\" == -- ]] || exit 2\n"
                "    [[ $(tty) == $(cat \"$SUDO_TEST_TTY_FILE\") ]] || exit 3\n"
                "    shift 2; exec \"$@\" ;;\n"
                "  -v) tty >\"$SUDO_TEST_TTY_FILE\"; exit $? ;;\n"
                "esac\n"
                "exit 2\n",
                encoding="utf-8",
            )
            fake_sudo.chmod(0o755)
            fake_zenity = bin_dir / "zenity"
            fake_zenity.write_text(
                "#!/usr/bin/env bash\nprintf '%s\\n' \"$@\" >\"$SUDO_TEST_DIALOG_FILE\"\nread -r progress; [[ $progress == 100 ]]\n",
                encoding="utf-8",
            )
            fake_zenity.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_TTY_FILE"] = str(tty_file)
            env["SUDO_TEST_LOG_FILE"] = str(log_file)
            env["SUDO_TEST_DIALOG_FILE"] = str(dialog_file)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/usr/bin/touch", str(output_file)],
                env=env, capture_output=True, text=True, timeout=5,
            )
            self.assertEqual(result.returncode, 0, (result.stdout, result.stderr, log_file.read_text(), tty_file.read_text() if tty_file.exists() else None))
            self.assertTrue(output_file.exists())
            self.assertTrue(tty_file.read_text(encoding="utf-8").startswith("/dev/pts/"))
            self.assertIn(f"/usr/bin/touch {output_file}", dialog_file.read_text(encoding="utf-8"))
            self.assertIn("--cancel-label=Cancel authentication", dialog_file.read_text(encoding="utf-8"))
            self.assertIn("--auto-close", dialog_file.read_text(encoding="utf-8"))

    def test_no_display_fails_clearly(self) -> None:
        env = fixture_environment()
        env.pop("DISPLAY", None)
        env.pop("WAYLAND_DISPLAY", None)
        env["SUDO_ASKPASS_PASSWORD_ONLY"] = "1"
        result = subprocess.run([str(WRAPPER)], env=env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("no desktop display", result.stderr)

    def test_cancel_stops_fingerprint_process_group(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            pid_file = root / "sudo.pid"
            cache_cleared = root / "cache-cleared"
            fake_sudo = bin_dir / "sudo"
            fake_sudo.write_text(
                "#!/usr/bin/env bash\n"
                "case \"${1:-}\" in\n"
                "  -n) exit 1 ;;\n"
                "  -k) : >\"$SUDO_TEST_CACHE_CLEARED\"; exit 0 ;;\n"
                "  -v) printf '%s\\n' \"$$\" >\"$SUDO_TEST_PID_FILE\"; exec sleep 30 ;;\n"
                "esac\n"
                "exit 2\n",
                encoding="utf-8",
            )
            fake_sudo.chmod(0o755)
            fake_zenity = bin_dir / "zenity"
            fake_zenity.write_text(
                "#!/usr/bin/env bash\nsleep 0.5\nexit 1\n",
                encoding="utf-8",
            )
            fake_zenity.chmod(0o755)
            fake_setsid = bin_dir / "setsid"
            fake_setsid.write_text(
                "#!/usr/bin/env bash\n/usr/bin/setsid -w \"$@\" &\nwait \"$!\"\n",
                encoding="utf-8",
            )
            fake_setsid.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env.pop("WAYLAND_DISPLAY", None)
            env["SUDO_GUI_METHOD"] = "fingerprint"
            env["SUDO_TEST_PID_FILE"] = str(pid_file)
            env["SUDO_TEST_CACHE_CLEARED"] = str(cache_cleared)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"],
                env=env,
                capture_output=True,
                text=True,
                timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("cancelled or dialog closed", result.stderr)
            self.assertTrue(pid_file.exists(), "fake sudo never started")
            self.assertFalse(cache_cleared.exists(), "cancel invalidated another sudo timestamp")
            pid = int(pid_file.read_text(encoding="utf-8").strip())
            for _ in range(10):
                try:
                    os.kill(pid, 0)
                except ProcessLookupError:
                    break
                time.sleep(0.05)
            else:
                self.fail("cancel left the fingerprint sudo process alive")

    def test_fingerprint_timeout_stops_process_group(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            pid_file = root / "sudo.pid"
            for name, body in {
                "sudo": (
                    "case \"${1:-}\" in\n"
                    "  -n) exit 1 ;;\n"
                    "  -v) printf '%s\\n' \"$$\" >\"$SUDO_TEST_PID_FILE\"; exec sleep 30 ;;\n"
                    "esac\nexit 2\n"
                ),
                "zenity": "exec sleep 30\n",
                "setsid": "/usr/bin/setsid -w \"$@\" &\nwait \"$!\"\n",
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_PID_FILE"] = str(pid_file)
            env["SUDO_GUI_FINGERPRINT_TIMEOUT"] = "1"
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("fingerprint timed out", result.stderr)
            self.assertTrue(pid_file.exists())
            pid = int(pid_file.read_text(encoding="utf-8").strip())
            for _ in range(10):
                try:
                    os.kill(pid, 0)
                except ProcessLookupError:
                    break
                time.sleep(0.05)
            else:
                self.fail("timeout left the fingerprint sudo process alive")

    def test_failed_fingerprint_never_falls_back_to_pkexec(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            marker = root / "pkexec-called"
            for name, body in {
                "sudo": "exit 1\n",
                "zenity": "exec sleep 30\n",
                "pkexec": 'touch "$SUDO_TEST_PKEXEC_MARKER"\n',
            }.items():
                script = bin_dir / name
                script.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
                script.chmod(0o755)
            env = fixture_environment()
            env["PATH"] = f"{bin_dir}:{env['PATH']}"
            env["DISPLAY"] = ":99"
            env["SUDO_TEST_PKEXEC_MARKER"] = str(marker)
            result = subprocess.run(
                [str(WRAPPER), "--run", "/bin/true"], env=env,
                capture_output=True, text=True, timeout=5,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("fingerprint sudo failed", result.stderr)
            self.assertFalse(marker.exists())


if __name__ == "__main__":
    unittest.main()
