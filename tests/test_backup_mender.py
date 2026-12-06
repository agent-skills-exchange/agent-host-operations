"""Source regressions only: no backup database, keyring, device or provider use."""
import json
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
NAMES=('framework-borg-vorta','mender-hosted')


def text(name):
    return re.sub(r'\s+',' ',' '.join(p.read_text() for p in (ROOT/'skills'/name).glob('*.md')))


class BackupMender(unittest.TestCase):
    def test_independent_documentation_closure_and_manifests(self):
        for name in NAMES:
            root=ROOT/'skills'/name
            self.assertEqual({p.name for p in root.iterdir()},
                {'SKILL.md','reference.md','dependencies.json','dependency-notes.md'})
            self.assertIn('agent-skills-exchange-dependencies: dependencies.json',(root/'SKILL.md').read_text())
            manifest=json.loads((root/'dependencies.json').read_text())
            self.assertEqual(manifest['credentials'],[])
            for path in root.glob('*.md'):
                for target in re.findall(r'\]\(([^)]+)\)',path.read_text()):
                    if '://' in target or target.startswith('#'):
                        continue
                    resolved=(path.parent/target.split('#',1)[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(),target)

    def test_backup_diagnosis_is_not_repair_or_disabled_validation(self):
        data=text('framework-borg-vorta')
        for phrase in ('not proof of corruption','borg check --repair','default route',
                       'sleep','keepalives cannot repair','silently disable validation',
                       'historical version','Borg2','sqlite3 -readonly','WAL',
                       'not automatically a good archive','not a restore drill'):
            self.assertTrue(phrase in data,phrase)

    def test_backup_preserves_local_history_credentials_and_completion_limits(self):
        data=text('framework-borg-vorta')
        for phrase in ('local-only Git history','unpushed branches','not assumed',
                       '/proc/*/environ','actual argv','first real successful archive',
                       'same repository','separate consequential actions','no autonomous polling',
                       'hooks stay private','current restore acceptance'):
            self.assertTrue(phrase in data,phrase)

    def test_mender_roles_identity_and_targeting_are_explicit(self):
        data=text('mender-hosted')
        for phrase in ('PAT belongs','tenant token','PAT into firmware','process argv',
                       'not the secret source of truth','soc_uid','not a credential',
                       'native_sim','explicit device UUID','force_installation false',
                       'confirm/rollback'):
            self.assertTrue(phrase in data,phrase)

    def test_mender_all_existing_storage_safety_constraints_remain(self):
        data=text('mender-hosted')
        for phrase in ('CONFIG_MENDER_STORAGE_DEPLOYMENT_DATA_CRC','CONFIG_NVS_DATA_CRC',
                       'non-CRC','independent NVS handle','empty or unowned','erase-aligned',
                       'power-loss commit/readback','generation exhaustion','never silently reseed',
                       'not authenticity or malicious rollback','same-device recoverable snapshot',
                       'exact-range writes','restoration deadlines','arithmetic/non-overlap only'):
            self.assertTrue(phrase in data,phrase)

    def test_client_pin_policy_and_historical_tool_limits_remain(self):
        data=text('mender-hosted')
        for phrase in ('full source SHA','all affected consumer manifests','drift-check',
                       'smoke matrix','CLI2.0.0 lacked a groups','upstream release/source',
                       'not a current','no blind token retries','no new resolver',
                       'Mass erase is not'):
            self.assertTrue(phrase.lower() in data.lower(),phrase)


if __name__=='__main__':
    unittest.main()
