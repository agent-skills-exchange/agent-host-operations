"""Offline source and literal-formatter regressions, never issue or execute grants."""
import importlib.util
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/ops-security'
TEXT = re.sub(r'\s+', ' ', ' '.join(p.read_text() for p in SKILL.glob('*.md')))


class OpsSecurityMethods(unittest.TestCase):
    def test_dependency_links_and_private_enforcement_boundary(self):
        self.assertEqual(json.loads((SKILL / 'dependencies.json').read_text())['credentials'], [])
        for path in SKILL.glob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if '://' not in target:
                    self.assertTrue((path.parent / target.split('#')[0]).is_file(), target)
        self.assertFalse((SKILL / 'scripts/action-approval-gui').exists())
        self.assertFalse((SKILL / 'keys').exists())

    def test_complete_workflow_and_no_automatic_scope_expansion(self):
        for phrase in ('one complete readable project agreement', 'included, excluded or unresolved',
                       'not automatic permission', 'actual executor host/guest/user',
                       'no grant union', 'never cache an allow decision'):
            self.assertIn(phrase.casefold(), TEXT.casefold())

    def test_worker_admission_and_desktop_limits(self):
        for phrase in ('outside worker write authority', 'subject-specific signed bindings',
                       'not itself an execution permit', 'hostile same-user processes',
                       'not a universal maximum', 'semantic content'):
            self.assertIn(phrase.casefold(), TEXT.casefold())

    def test_signature_display_and_hardware_are_distinct(self):
        for phrase in ('does NOT verify cryptographic signatures', 'not automatically green',
                       'Return0', 'Europe/London', '--no-markup', 'never request/test/cache/infer',
                       'rendering warning invalidates', 'File check/open is not atomic'):
            self.assertIn(phrase, TEXT)

    def test_single_item_secret_and_offline_recovery(self):
        for phrase in ('single-item resolver', 'not vault discovery', 'identifier-only SDK',
                       'not secret recapture', 'cannot fall through', 'offline recovery environment',
                       'never routine desktop', 'independently trusted recovery route'):
            self.assertIn(phrase, TEXT)

    def test_inventory_sbom_and_freshness(self):
        for phrase in ('stable local asset IDs', 'CycloneDX JSON', 'supplier SPDX',
                       'registry manifest/platform digests', 'CVE/GHSA/vendor aliases',
                       'staleness is not remediation', 'Required-but-deferred', 'new repository'):
            self.assertIn(phrase, TEXT)

    def test_safe_maintenance_closure_and_monitoring(self):
        for phrase in ('resume only the unfinished phase', 'Daemon-reload does not restart',
                       'not a leak test', 'principal\'s decision and expiry',
                       'schedule/cadence', 'keep unset until agreed', 'not model polling'):
            self.assertIn(phrase, TEXT)

    def test_previous_validator_is_not_replaced_or_promoted(self):
        self.assertTrue((SKILL / 'scripts/briar_comms_window.py').is_file())
        for phrase in ('NOT a signature verifier', 'maximum interval remains24hours',
                       'not an authenticated agent identity'):
            self.assertIn(phrase, TEXT)


def load_tests(loader, standard_tests, pattern):
    scripts = SKILL / 'scripts'
    spec = importlib.util.spec_from_file_location('public_approval_presentation_tests',
                                                 scripts / 'test_approval_presentation.py')
    original_path = list(sys.path)
    try:
        sys.path.insert(0, str(scripts))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # Real GTK fixtures run separately on Xvfb, never the user's live desktop.
        standard_tests.addTests(loader.loadTestsFromTestCase(module.PresentationTests))
    finally:
        sys.path[:] = original_path
    return standard_tests


if __name__ == '__main__':
    unittest.main()
