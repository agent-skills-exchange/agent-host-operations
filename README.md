# Agent host operations

Optional reusable host-operation source. Project-authority, approval/secret and
maintenance methods, the original communications scope contract and a literal
approval-display helper are under [ops-security](skills/ops-security/SKILL.md).
This is not an installed authority service. It never issues grants, verifies
hardware signatures, sends messages or grants permission to operate a host.
Private enforcement and held mapped source remain outside this delivery.

Additional optional procedures:

- [Agent runtime security](skills/agent-runtime-security/SKILL.md): authority-first
  runtime layering, decision-grade prompts, enrollment and evidence boundaries.
- [Self-hosted Foundries](skills/foundries-self-hosted/SKILL.md): separate factory
  trust, login/TUF/OTA evidence, client/build limits and recovery boundaries.
- [Hetzner Robot](skills/hetzner-robot/SKILL.md): exact host/reset/Rescue decisions,
  vendor-contact separation, storage recovery and stateless firewall evidence.
- [Borg/Vorta backups](skills/framework-borg-vorta/SKILL.md): stable SSH path,
  profile/exclude/validation decisions, bounded status and real restore evidence.
- [Hosted Mender](skills/mender-hosted/SKILL.md): tenant/PAT roles, exact artifact/
  device targeting, shared-client pin policy and updater storage compatibility.
- [Lab-board SSH](skills/lab-board-ssh/SKILL.md): exact target/key checks,
  bounded transport, private inventory and separate serial/reset ownership.
- [Windows VM access](skills/windows-vm-access/SKILL.md): verified existing VM,
  console-pinned SSH identity, explicit-target PowerShell stdin helper and
  phase-specific native GUI, storage, recovery and USB/IP evidence limits.
- [Harness capsules](skills/harness-capsules/SKILL.md): golden source, dependency
  overlays, stopped proposals, lifecycle evidence, cutover and recovery.
- [Cursor workers](skills/cursor-worker/SKILL.md): My Machines architecture,
  target/repository routing, clone sequence, baseline/profile and health checks.
- [Authenticated browser research](skills/browser-authenticated-research/SKILL.md):
  human-browser login, safe exports and temporary localhost-only Mailpit access.


These are procedural packages, not shipped deployment implementations or
proof of live host compatibility. No private inventory, signer/approval broker,
bootstrap script, account route, session, credential or migration history is
included. Conditional tools must be preflighted for the selected procedure;
reading guidance performs no operation or automatic installation. Live host,
credential, privilege, cutover and retirement actions retain their own approvals.
Windows access includes its real explicit-target stdin helper; its limitations
and required caller safeguards are documented, not treated as an authority gate.

Python3.11+ standard library for offline tests. Optional approval rendering needs
PyGObject/GTK3/Gdk/Pango and timezone data; isolated display tests use Xvfb and
never sign or execute a proposal. Run `python3 -I -B -m unittest discover -s tests -v`.
Run the separately pinned marketplace checker with
`python3 -I -B scripts/validate-marketplace.py /approved/briar-harness-checkout`.
No live account, credential, service, network or hardware operation in tests.

Original contributions GPL-3.0-or-later; reused CI/checker GPL-3.0-only headers
are retained. See LICENSE and NOTICE.md. No installed policy, signer registry,
private account/host settings or source history is included.

Assisted-by: Briar

## Remaining optional host source

- [host-access](skills/host-access/SKILL.md)
- [kill-switch](skills/kill-switch/SKILL.md)
- [nixos-agent-host](skills/nixos-agent-host/SKILL.md)

These packages remain optional. Source inclusion grants no host access,
privilege, process-stop or installation authority. See QUALIFICATION.md.
