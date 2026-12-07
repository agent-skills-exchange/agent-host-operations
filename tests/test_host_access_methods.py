"""Offline source regressions, not live access or security enforcement tests."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/host-access'
TEXT = re.sub(r'\s+', ' ', ' '.join(p.read_text() for p in SKILL.glob('*.md')))


class HostAccessMethods(unittest.TestCase):
    def test_independent_source_and_dependency_closure(self):
        self.assertEqual({p.name for p in SKILL.iterdir()},
                         {'SKILL.md', 'reference.md', 'dependency-notes.md', 'dependencies.json'})
        self.assertEqual(json.loads((SKILL / 'dependencies.json').read_text())['credentials'], [])
        for path in SKILL.glob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if '://' not in target:
                    resolved = (path.parent / target.split('#')[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(), target)

    def test_private_inventory_and_actual_target_boundary(self):
        for phrase in ('pointer-only', 'host key', 'virtualisation role', '403',
                       'runner-group', 'live listener health', 'Personal and shared memory',
                       'human-only', 'disabling SSH host-key or TLS verification'):
            self.assertIn(phrase, TEXT)

    def test_capacity_storage_and_concurrency(self):
        for phrase in ('no-local Yocto/BitBake/KAS', 'not capacity isolation',
                       'entire heavy phase', 'synchronous', 'compiler ABI',
                       'serialize heavy', 'no formal', 'driver/runtime ABI'):
            if phrase == 'no formal':
                self.assertIn('Absence of a formal mutex', TEXT)
            else:
                self.assertIn(phrase, TEXT)

    def test_observability_limits_are_not_workload_failure(self):
        for phrase in ('lost observability', 'constant-time', 'no-polling',
                       'nohup alone', 'dead child', 'return false explicitly',
                       'total execution deadlines'):
            self.assertIn(phrase, TEXT)

    def test_isolation_and_private_executor_limits(self):
        for phrase in ('separate-kernel VM', 'not east-west isolation',
                       'Withholding AAAA', 'status226', 'security-posture',
                       'resets forwarding', 'Queue count alone', 'mutable image URL'):
            self.assertIn(phrase, TEXT)

    def test_recovery_physical_and_transport_evidence(self):
        for phrase in ('writable-layer files', 'sole recovery copy', 'clean export',
                       'raw attributes', 'writer on the destination native',
                       'Multiple device records', 'closer-placement',
                       'not recipient receipt', 'current pins'):
            self.assertIn(phrase, TEXT)


if __name__ == '__main__':
    unittest.main()
