"""Documentation regressions only, without credentials or infrastructure calls."""
import json
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
NAMES=('foundries-self-hosted','hetzner-robot')


def text(name):
    return re.sub(r'\s+',' ',' '.join(p.read_text() for p in (ROOT/'skills'/name).glob('*.md')))


class ProviderGuidance(unittest.TestCase):
    def test_independent_procedure_closure(self):
        for name in NAMES:
            root=ROOT/'skills'/name
            self.assertEqual({p.name for p in root.iterdir()},
                {'SKILL.md','reference.md','dependencies.json','dependency-notes.md'})
            self.assertIn('agent-skills-exchange-dependencies: dependencies.json',(root/'SKILL.md').read_text())
            self.assertEqual(json.loads((root/'dependencies.json').read_text())['credentials'],[])
            for path in root.glob('*.md'):
                for target in re.findall(r'\]\(([^)]+)\)',path.read_text()):
                    if '://' in target or target.startswith('#'):
                        continue
                    resolved=(path.parent/target.split('#',1)[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(),target)

    def test_foundries_scope_freeze_presence_and_secret_handling(self):
        data=text('foundries-self-hosted')
        for phrase in ('SaaS','chain-of-trust freeze','hardware authentication completed',
                       'cached unlock','break-glass','Secure and SameSite=Strict','X-CSRF-Token',
                       'raw secret token','unsafe handling','RFC3339','devices:write',
                       'server unblock timestamp','new instance, datadir, OU'):
            self.assertTrue(phrase in data,phrase)

    def test_foundries_tls_history_and_deviceca_are_not_interchangeable(self):
        data=text('foundries-self-hosted')
        for phrase in ('factory-CA-signed leaf','public-CA','later selected profile',
                       'did not reconcile or qualify','LoadDeviceCa','device-ca.key',
                       'multi-PEM','separate UI/device','live pki-init'):
            self.assertTrue(phrase in data,phrase)

    def test_foundries_registration_tuf_and_real_content_gates_remain(self):
        data=text('foundries-self-hosted')
        for phrase in ('without trailing slash','-T','-t','devices:create','x-ats-tags',
                       'updates/{tag}/tuf/1.root.json','Upload alone','apps/apps',
                       'apps/blobs','target architecture','COMPOSE_APPS_PROXY',
                       'fetch-only','additional certificate','not necessarily read-only'):
            self.assertTrue(phrase in data,phrase)

    def test_foundries_build_and_restore_are_distinct_proof_classes(self):
        data=text('foundries-self-hosted')
        for phrase in ('BBLAYERS','TMPDIR','basehashes','noninteractive',
                       'SOURCE_DATE_EPOCH','bit-identical','Manufacturing-tool variants',
                       'console UART separate from OTG','stop only owned clients',
                       'never clone a live datadir','hostname-only','field acceptance'):
            self.assertTrue(phrase.lower() in data.lower(),phrase)

    def test_robot_escalation_destructive_and_vendor_contact_gates_remain(self):
        data=text('hetzner-robot')
        for phrase in ('type=man','could not cancel','host-wide','not supported',
                       'two distinct confirmations','confirmations alone are not',
                       'exact destination','downtime/intervention','never an automatic step',
                       'not an independent backup','complete account inventory'):
            self.assertTrue(phrase in data,phrase)

    def test_robot_disk_boot_and_dual_stack_stateless_firewall_evidence(self):
        data=text('hetzner-robot')
        for phrase in ('attributes5/197/198/199','PASSED','physical serial changed',
                       'completed resilver','ID_NET_NAME_ONBOARD','software RAID',
                       'stateless packet filter','TCP ACK','ports53/123','ICMPv6',
                       'AAAA','filter_ipv6','whitelist_hos','negative vantage point',
                       'unrelated Proxmox/guest policy','not repeated model polling'):
            self.assertTrue(phrase in data,phrase)


if __name__=='__main__':
    unittest.main()
