"""Documentation regressions only, not host, authority or platform qualification."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {'harness-capsules', 'cursor-worker', 'browser-authenticated-research', 'nixos-agent-host'}


def text(name):
    raw = '\n'.join((ROOT/'skills'/name/part).read_text() for part in ('SKILL.md', 'reference.md'))
    return re.sub(r'\s+', ' ', raw.replace('**', ''))


class HostGuidance(unittest.TestCase):
    def test_collection_contains_independent_procedural_packages(self):
        index = json.loads((ROOT/'dependencies.json').read_text())
        self.assertEqual(set(index['skills']), (NAMES | {'ops-security', 'lab-board-ssh', 'windows-vm-access', 'framework-borg-vorta', 'mender-hosted', 'foundries-self-hosted', 'hetzner-robot', 'agent-runtime-security'}) | {'host-access', 'kill-switch', 'nixos-agent-host'})
        for name in NAMES:
            path = ROOT/'skills'/name
            self.assertEqual({p.name for p in path.iterdir()},
                             {'SKILL.md', 'reference.md', 'dependencies.json', 'dependency-notes.md'})
            self.assertIn('agent-skills-exchange-dependencies: dependencies.json', (path/'SKILL.md').read_text())
            manifest = json.loads((path/'dependencies.json').read_text())
            self.assertEqual(manifest['features'], ['guidance', 'operator-procedure'])
            self.assertEqual(manifest['credentials'], [])

    def test_all_relative_markdown_links_resolve_without_private_roots(self):
        for name in NAMES:
            for path in (ROOT/'skills'/name).glob('*.md'):
                for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                    if '://' in target or target.startswith('#'):
                        continue
                    self.assertFalse(target.startswith('/'), target)
                    resolved = (path.parent/target.split('#', 1)[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(), target)

    def test_no_site_inventory_private_root_or_shipped_deployer(self):
        for name in NAMES:
            data = text(name)
            # Exact site identities stay in the private publication audit.
            self.assertFalse(re.search(r'/home/[^/]+/', data), 'personal filesystem root')
            addresses = set(re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', data))
            self.assertLessEqual(addresses, {'127.0.0.1', '0.0.0.0'})
            self.assertFalse((ROOT/'skills'/name/'scripts').exists())
            self.assertNotIn('.skillspector-baseline.yaml', data)

    def test_capsule_isolation_closure_and_failure_rules_remain(self):
        data = text('harness-capsules')
        for phrase in ('unprivileged LXC', 'Hostile', 'content-addressed', 'transitive',
                       'collision', 'anti-replay', 'atomically', 'stopped/retained',
                       'absolute runtime paths', 'after provisioning', 'readiness bounds',
                       'one active transport', 'destructive-action', 'encrypted',
                       'historical archives', 'shared/personal memory'):
            self.assertTrue(phrase in data, phrase)

    def test_worker_architecture_cost_and_host_repo_boundaries_remain(self):
        data = text('cursor-worker')
        for phrase in ('cloud inference is billed', 'repository A', 'repository B',
                       'cross-LAN', '0640', 'per-repository', 'no bootstrap executable',
                       'no inbound ports', 'Node22', 'on demand', 'isolation reduction',
                       'source locations', 'backup/restore'):
            self.assertTrue(phrase in data, phrase)

    def test_browser_session_and_mailpit_safety_are_distinct_from_acceptance(self):
        data = text('browser-authenticated-research')
        for phrase in ('Cookies stay', 'metadata first', 'localhost-only', '127.0.0.1',
                       'terminate the listener', 'verify nothing is listening',
                       'not API/CLI credentials', 'not prove product', 'OTP',
                       'same browser', 'actual product boundary'):
            self.assertTrue(phrase in data, phrase)

    def test_nixos_keeps_real_sandbox_cold_boot_and_desktop_gates(self):
        data = text('nixos-agent-host')
        for phrase in ('Nix build isolation does not', 'two independent access paths',
                       'cold-boot interface names', 'DynamicUser', 'bubblewrap',
                       'outside configured writable roots', 'system message-bus',
                       'nixos-rebuild boot', 'Xvfb', 'libgbm', 'suspend/resume'):
            self.assertTrue(phrase in data, phrase)
        self.assertIn('agent-engineering-workflows/blob/main/skills/nix-devshell', data)


if __name__ == '__main__':
    unittest.main()
