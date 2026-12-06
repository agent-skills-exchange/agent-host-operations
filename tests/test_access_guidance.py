"""Pure source/payload checks, never live SSH, Windows, boards or disks."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
HELPER=ROOT/'skills/windows-vm-access/scripts/windows-ps-stdin.sh'


def content(name):
    return re.sub(r'\s+',' ',' '.join(p.read_text() for p in (ROOT/'skills'/name).rglob('*.md')))


class AccessGuidance(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.bin=self.root/'bin'; self.bin.mkdir()
        self.known=self.root/'known-hosts'; self.known.write_text('synthetic known host\n')
        self.script=self.root/'script.ps1'; self.script.write_text("Write-Output 'synthetic-only'\n")
        self.capture=self.root/'capture.json'
        mock=self.bin/'ssh'
        mock.write_text('#!/usr/bin/env python3\nimport json,os,sys\n'
            'from pathlib import Path\n'
            'Path(os.environ["TASK_TEST_CAPTURE"]).write_text(json.dumps({"argv":sys.argv[1:],"stdin":sys.stdin.read()}))\n'
            'sys.exit(int(os.environ.get("TASK_TEST_SSH_RC","0")))\n')
        mock.chmod(0o700)
        self.env=dict(os.environ,PATH=str(self.bin)+':/usr/bin:/bin',TASK_TEST_CAPTURE=str(self.capture))

    def invoke(self,args=None,rc='0'):
        return subprocess.run(['bash',str(HELPER)]+(args if args is not None else
            ['operator@example.invalid',str(self.known),str(self.script)]),
            capture_output=True,text=True,timeout=5,env=dict(self.env,TASK_TEST_SSH_RC=rc))

    def test_usage_and_target_validation_do_not_launch_transport(self):
        for args in ([],['x'],['-Fconfig',str(self.known),str(self.script)],
                     ['x;echo',str(self.known),str(self.script)],['x y',str(self.known),str(self.script)]):
            self.assertEqual(self.invoke(args).returncode,2)
            self.assertFalse(self.capture.exists())

    def test_missing_files_fail_before_transport(self):
        for args in (['host',str(self.root/'absent'),str(self.script)],
                     ['host',str(self.known),str(self.root/'absent')]):
            self.assertEqual(self.invoke(args).returncode,2)
            self.assertFalse(self.capture.exists())

    def test_whitespace_in_resolved_known_hosts_path_is_rejected(self):
        spaced=self.root/'known hosts'; spaced.write_text('synthetic\n')
        self.assertEqual(self.invoke(['host',str(spaced),str(self.script)]).returncode,2)
        self.assertFalse(self.capture.exists())

    def test_single_guarded_payload_and_host_checks_are_retained(self):
        result=self.invoke(); self.assertEqual(result.returncode,0,result.stderr)
        record=json.loads(self.capture.read_text()); args=record['argv']; payload=record['stdin']
        self.assertEqual(payload.count('synthetic-only'),1)
        self.assertTrue(payload.startswith('$ErrorActionPreference = "Stop"\ntry {\n & {\n'))
        self.assertTrue(payload.endswith('[Console]::Error.WriteLine($_.Exception.Message)\n exit 1\n}\n'))
        for value in ('-T','BatchMode=yes','IdentitiesOnly=yes','StrictHostKeyChecking=yes',
                      'UserKnownHostsFile='+str(self.known.resolve()),'ConnectTimeout=6',
                      'ServerAliveInterval=15','ServerAliveCountMax=2'):
            self.assertIn(value,args)
        self.assertEqual(args[-7:],['operator@example.invalid','powershell.exe','-NoLogo','-NoProfile','-NonInteractive','-Command','-'])
        self.assertNotIn('ExecutionPolicy',payload+' '.join(args))

    def test_transport_failure_is_not_reported_as_success(self):
        self.assertEqual(self.invoke(rc='43').returncode,43)

    def test_helper_has_valid_bash_syntax(self):
        result=subprocess.run(['bash','-n',str(HELPER)],capture_output=True,timeout=5)
        self.assertEqual(result.returncode,0)

    def test_new_relative_links_and_dependency_sources_are_declared(self):
        for name in ('lab-board-ssh','windows-vm-access'):
            directory=ROOT/'skills'/name
            self.assertIn('agent-skills-exchange-dependencies: dependencies.json',(directory/'SKILL.md').read_text())
            for path in directory.rglob('*.md'):
                for target in re.findall(r'\]\(([^)]+)\)',path.read_text()):
                    if '://' in target or target.startswith('#'):
                        continue
                    self.assertFalse(target.startswith('/'))
                    resolved=(path.parent/target.split('#',1)[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(),target)
            data=json.loads((directory/'dependencies.json').read_text())
            self.assertEqual(data['credentials'],[])

    def test_board_identity_keys_serial_and_power_limits_are_distinct(self):
        data=content('lab-board-ssh')
        for phrase in ('fresh connection','does not reverify','volatile address','public key',
            'logical TTY owner','loopback-only','programming OTG','soft nRESET','Ganged power',
            'no barrel/OTG/other supply','visudo -c','not a portable blanket','Network scanning'):
            self.assertTrue(phrase in data,phrase)

    def test_windows_access_admin_storage_and_native_acceptance_remain_separate(self):
        data=content('windows-vm-access').replace('**','')
        for phrase in ('console','StrictHostKeyChecking=yes','UTF-16LE','8191','actual SSH token',
            'LocalAccountTokenFilterPolicy','BLKCACHE_IOERR','VERR_INVALID_PARAMETER',
            '0x8000000000000001','250MiB','GetDpiForWindow','zero-frame captures',
            'fixture library','VHCI','handback','$LASTEXITCODE','no output cap'):
            self.assertTrue(phrase in data,phrase)

    def test_registry_example_is_explicitly_synthetic(self):
        data=(ROOT/'skills/lab-board-ssh/board-registry.example.yaml').read_text()
        self.assertIn('Synthetic documentation only',data)
        self.assertIn('.example.invalid',data)
        self.assertIn('no-live-identity-or-qualification-claim',data)


if __name__=='__main__':
    unittest.main()
