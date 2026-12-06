"""Pure tests only: no signature, registry, token, process or network access."""
import copy
from datetime import datetime, timedelta, timezone
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('scope_contract', ROOT/'skills/ops-security/scripts/briar_comms_window.py')
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
NOW = datetime(2026, 10, 5, 12, tzinfo=timezone.utc)
RESOURCE = {'transport': 'telegram', 'operation': 'send', 'recipient': 'example-group',
            'chat_id': -10099, 'message_thread_id': 9}
KW = {'executor': '/synthetic/window.py', 'source_hash': 'synthetic-source',
      'dependencies': {'/synthetic/transport.py': 'synthetic-dependency'},
      'verifier': '/synthetic/verifier', 'uid': 1000, 'cwd': Path('/synthetic/workspace')}


def grant():
    return {'schema': M.SCHEMA, 'bindings': {'resource': copy.deepcopy(RESOURCE),
        'subject': 'current Codex root agent', 'unix_uid': 1000,
        'workspace': '/synthetic/workspace', 'executor': KW['executor'],
        'executor_sha256': KW['source_hash'], 'dependencies': copy.deepcopy(KW['dependencies'])},
        'authority': {'signature_namespace': M.SCHEMA, 'verifier_identity': KW['verifier'],
            'non_transferable': True, 'non_delegable': True, 'nonce': 'synthetic-nonce',
            'issued_at': '2026-10-05T11:00:00Z', 'expires_at': '2026-10-05T13:00:00Z'}}


class ContractTests(unittest.TestCase):
    def denied(self, value, **kw):
        with self.assertRaises(M.Denied):
            M.validate_contract(value, RESOURCE, NOW, **dict(KW, **kw))

    def test_exact_contract_returns_expiry_nonce(self):
        expiry, nonce = M.validate_contract(grant(), RESOURCE, NOW, **KW)
        self.assertEqual(expiry, NOW+timedelta(hours=1))
        self.assertEqual(nonce, 'synthetic-nonce')

    def test_every_resource_field_is_bound(self):
        for field in RESOURCE:
            with self.subTest(field=field):
                g = grant(); g['bindings']['resource'][field] = 'different'
                self.denied(g)

    def test_every_subject_source_and_dependency_binding(self):
        for field in ('subject', 'unix_uid', 'workspace', 'executor', 'executor_sha256', 'dependencies'):
            with self.subTest(field=field):
                g = grant(); g['bindings'][field] = 'different'
                self.denied(g)

    def test_extra_binding_and_schema(self):
        g = grant(); g['bindings']['worker'] = 'another'; self.denied(g)
        g = grant(); g['schema'] = 'another'; self.denied(g)

    def test_workspace_must_be_absolute_and_current(self):
        g = grant(); g['bindings']['workspace'] = 'relative'; self.denied(g)
        self.denied(grant(), cwd=Path('/synthetic/other'))
        self.denied(grant(), uid=1001)

    def test_namespace_verifier_transfer_and_delegation(self):
        for field, value in [('signature_namespace', 'other'), ('verifier_identity', 'other'),
                             ('non_transferable', False), ('non_delegable', False)]:
            with self.subTest(field=field):
                g = grant(); g['authority'][field] = value; self.denied(g)

    def test_time_bounds_and_existing_maximum(self):
        for issued, expires in [('2026-10-05T13:00:00Z', '2026-10-05T14:00:00Z'),
                                ('2026-10-05T11:00:00Z', '2026-10-05T12:00:00Z'),
                                ('2026-10-04T11:00:00Z', '2026-10-05T13:00:00Z'),
                                ('invalid', '2026-10-05T13:00:00Z')]:
            g = grant(); g['authority'].update(issued_at=issued, expires_at=expires)
            self.denied(g)

    def test_safe_nonce(self):
        for value in ('', '../escape', 'x'*129, None):
            g = grant(); g['authority']['nonce'] = value; self.denied(g)

    def test_invalid_authority_and_bindings(self):
        for field in ('authority', 'bindings'):
            g = grant(); g[field] = []; self.denied(g)

    def test_manifest_and_no_private_runtime(self):
        manifest = json.loads((ROOT/'skills/ops-security/dependencies.json').read_text())
        scoped = [s for s in manifest['software'] if 'scope-contract' in s['applies_to']]
        self.assertEqual({s['id'] for s in scoped}, {'python'})
        self.assertTrue(scoped[0]['required'])
        self.assertEqual({s['id'] for s in manifest['software']},
                         {'python', 'pygobject', 'gtk-gdk-pango', 'tzdata', 'xvfb',
                          'openssh', 'openssl', 'bitwarden', 'systemd'})
        self.assertTrue(all(not s['required'] for s in manifest['software'] if s['id'] != 'python'))
        self.assertEqual(manifest['network'], [])
        self.assertEqual(manifest['credentials'], [])
        self.assertFalse(any(p.is_symlink() for p in ROOT.rglob('*')))
        self.assertFalse(any(ROOT.rglob('*.pyc')))


if __name__ == '__main__':
    unittest.main()
