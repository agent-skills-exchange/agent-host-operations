"""Documentation regressions plus isolated original helper suites, never live trip."""
import importlib.util
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/kill-switch'
TEXT = re.sub(r'\s+', ' ', ' '.join(p.read_text() for p in SKILL.glob('*.md')))


class KillSwitchSource(unittest.TestCase):
    def test_scoped_source_and_dependency_closure(self):
        self.assertEqual({p.name for p in SKILL.iterdir()},
                         {'SKILL.md', 'reference.md', 'dependency-notes.md', 'dependencies.json', 'scripts'})
        self.assertEqual(json.loads((SKILL / 'dependencies.json').read_text())['credentials'], [])
        for path in SKILL.glob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                self.assertTrue((path.parent / target).is_file(), target)
        self.assertFalse((SKILL / 'install').exists())
        self.assertFalse((SKILL / 'keys').exists())

    def test_no_live_arming_or_claimed_root_boundary(self):
        for phrase in ('dry-run-only', 'not a root-owned enforcement boundary',
                       'Do not remove the dry-run', 'No disk wipe', 'cloud agents',
                       'No new passwordless', 'controlled target-laptop drill'):
            self.assertIn(phrase, TEXT)

    def test_private_disable_and_recovery_contract(self):
        for phrase in ('root-only revocation nonce', 'intentionally indefinite',
                       'backup presence key', 'not principal identity',
                       'not a short pause', 'Cancel does not restart AI'):
            self.assertIn(phrase, TEXT)

    def test_process_helper_limits_are_explicit(self):
        for phrase in ('not atomic pidfd', 'not evidence that each signal succeeded',
                       'defaults to real signaling', 'no authority',
                       'five-second timeout', 'not independent secret-lock acceptance'):
            self.assertIn(phrase, TEXT)

    def test_authentication_is_not_authority_or_silent_fallback(self):
        for phrase in ('not a YubiKey PIN', 'same PTY', 'no automatic pkexec fallback',
                       'existing sudo timestamp', 'forbids selecting',
                       'not the eventual target command', 'not the hardware action-approval verifier'):
            self.assertIn(phrase, TEXT)

    def test_installer_and_live_gaps_remain_private(self):
        for phrase in ('not every installer/payload byte', 'not an independent trust anchor',
                       'No design, installer', 'residual risk', 'no real sudo',
                       'not live fingerprint/PAM'):
            self.assertIn(phrase, TEXT)


def load_tests(loader, standard_tests, pattern):
    for name in ('test_kill_ai', 'test_sudo_askpass_gui'):
        spec = importlib.util.spec_from_file_location(name + '_source', SKILL / 'scripts' / (name + '.py'))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        standard_tests.addTests(loader.loadTestsFromModule(module))
    return standard_tests


if __name__ == '__main__':
    unittest.main()
