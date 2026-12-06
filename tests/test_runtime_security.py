"""Offline procedural regressions; no policy, credential, service or model calls."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/agent-runtime-security'
TEXT = re.sub(r'\s+', ' ', ' '.join(p.read_text() for p in SKILL.glob('*.md')))


class RuntimeSecurity(unittest.TestCase):
    def test_self_contained_procedure_without_deployed_controls(self):
        self.assertEqual({p.name for p in SKILL.iterdir()},
                         {'SKILL.md', 'reference.md', 'dependencies.json', 'dependency-notes.md'})
        self.assertEqual(json.loads((SKILL / 'dependencies.json').read_text())['credentials'], [])
        self.assertIn('disable-model-invocation: true', (SKILL / 'SKILL.md').read_text())
        for path in SKILL.glob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if '://' not in target:
                    self.assertTrue((path.parent / target).is_file(), target)

    def test_authority_is_not_routing_or_another_touch(self):
        for phrase in ('Authority before routing', 'Never cache allow decisions',
                       'not add another human approval', 'never substitute',
                       'separate explicit posture review', 'not automatically permit or prohibit merging'):
            self.assertIn(phrase, TEXT)

    def test_confirm_referent_class_verb_and_parsing(self):
        for phrase in ('Correct action class', 'actual person, path, PR', 'matching verb',
                       'multiline message', 'shell separator', 'stderr redirection',
                       'Cancellation must not be misreported', 'not identity proof'):
            self.assertIn(phrase, TEXT)

    def test_actual_execution_and_enforcement_remain_unproven(self):
        for phrase in ('allow AND deny', 'same-user caches', 'successful vote',
                       'Access denied', 'after reload', 'may rewrite hooks',
                       'not a recommendation to add model polling'):
            self.assertIn(phrase, TEXT)

    def test_oauth_single_holder_and_supported_secret_handoff(self):
        for phrase in ('one live holder', 'one-way credential-sync',
                       'stale local refresh', 'exact removal scope',
                       'epoch milliseconds', 'Actual CLI help/API', 'Do not print'):
            self.assertIn(phrase, TEXT)

    def test_optional_appsec_and_historical_policy_are_not_core_or_permission(self):
        for phrase in ('not a universal always-loaded-core', 'unknown_tools: allow',
                       'complete core-tool allowlist', 'login and ignore-issue',
                       'source disclosure', 'feed entitlement', 'application npm prefix'):
            self.assertIn(phrase, TEXT)

    def test_review_ownership_privacy_completion_and_budget_boundaries(self):
        for phrase in ('retained privately', 'agent-working-practices',
                       'without automatic fallback', 'captured model/runtime',
                       'Bytes are not tokens', 'Provider caps belong',
                       'payloads only wake', 'Never reconstruct'):
            self.assertIn(phrase, TEXT)

    def test_no_enrollment_cleanup_or_monitoring_by_loading(self):
        for phrase in ('preserve unrelated changes', 'No live policy',
                       'never changed by loading', 'not diagnostic fixes',
                       'No new receiver'):
            self.assertIn(phrase, TEXT)
        self.assertFalse((SKILL / 'scripts').exists())


if __name__ == '__main__':
    unittest.main()
