---
name: hetzner-robot
description: Plan scoped Hetzner dedicated-server diagnosis, reset/Rescue/rebuild and firewall work without confusing investigation, vendor intervention or destructive authority.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Hetzner Robot

Use for the selected dedicated-server Robot account, Rescue, reset/power or
rebuild workflow. This package provides procedures, not an API client, credential,
server inventory, production window or permission to operate infrastructure.
Keep separate accounts, resources, secrets and recovery routes separate.

## Non-negotiables

1. `type=man` requests a data-centre technician; it is not an ordinary reset and
   the historical API could not cancel it. Require explicit current-session
   human confirmation of that intervention plus independently verified live
   action-bound authority. Never infer it from reboot/reset or support access.
2. `sw`/`hw` resets are host-wide, high-risk actions. A single wedged guest or an
   offline runner does not justify escalating to the whole dedicated server.
3. Confirm exact host/action/window before POST reset or Rescue activation plus
   reboot that removes production SSH. A capability or status observation is
   not permission, and a prior confirmation does not cover a different action.
4. If operating_status says sw/hw is not supported, stop and ask. Do not
   escalate automatically to man, another account or a destructive rebuild.
5. Disk wipe/reinstall needs two distinct confirmations: the chosen method and
   exact destructive target/preservation plan. Independently verified authority
   and proved recoverable backups remain required; confirmations alone are not
   identity proof or a waiver of production/security gates.
6. Investigation is not vendor-contact authority. Prepare read-only evidence and
   a draft, but do not open/reply/extend support until the principal approves the
   exact destination, topic/body, attachments and downtime/intervention permission.

## Restart ladder

Prefer a separately authorised guest restart when the host is reachable. A host
reboot requires its own current scope/confirmation; Robot sw/hw requires a
separate host-wide decision when the host is unreachable. `type=man` is never an
automatic step in this ladder. Do not confuse a stalled guest with a dead host.

Read-only GET/SSH diagnosis, an already chartered firewall action and an OS reboot
inside an approved window still require actual operation/resource coverage. They
do not inherit the manual-intervention permission or permission to contact support.

## Rescue/rebuild and coverage

Prove backup and current recovery → choose/confirm method and exact target →
separately approved Rescue/key and reboot → install/restore → firewall/recovery
validation → disarm Rescue. Preserve independent console access throughout.
Details: [reference.md](reference.md).

Inventory/advisory coverage must include the explicitly scoped account's actual
hardware and hosted workloads, not just already-known host records. Keep each
account separate and report additional resources as gaps. Robot's dedicated-
server view alone does not prove complete account inventory. Guidance grants no
account discovery, scan, reset, reinstall, vendor contact or production change.
