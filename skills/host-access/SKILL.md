---
name: host-access
description: Select and verify a separately authorised host, guest, runner or network route using private canonical inventory and bounded access/recovery evidence.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Host access

Optional method source, not a public machine directory, SSH configuration,
credential resolver, provisioner or deployed authority/control service. Load only
for the selected resource and phase. The operator's private directory supplies
actual host/account/port/guest/service identifiers and local restrictions.

## Start with the correct target

1. Establish exact task, account, resource, action and live authority. Reachability,
   possession of a credential or a remembered host entry grants no permission.
2. Resolve the canonical private record. Keep the directory pointer-only: update
   addresses at their owning source, not in competing copies. Never publish
   people, household locations, network inventories, secret mappings or memory.
3. Use a bounded probe appropriate to the approved action. Check the trusted SSH
   host identity and actual OS/virtualisation role before longer diagnosis. A
   hostname or open port alone does not distinguish hypervisor from guest.
4. Confirm route/VPN/tunnel/backend separately. Volatile DHCP addresses and old
   monitor defaults can be stale. Correct the canonical record only under actual
   write authority; do not keep debugging an unverified endpoint.
5. Resolve only the needed secret through the operator's approved route. Never
   inline it, read private keys or mint replacement keys to repair access. Use
   the configured Git wrapper for every Git command and subprocess, not a new
   SSH/key override. A failed authentication route is not permission to switch.

Do not reproduce historical recipes disabling SSH host-key or TLS verification.
Console-pinned identity and authenticated transport remain required. User-owned
key-kit generation/verification remains a human-only operation where so configured;
normal credentials do not substitute for action-bound authority.

## Choose the matching procedure

- [reference.md](reference.md): network/runner identity, capacity, bounded
  observability, service replacement, isolation and physical-link evidence.
- [Harness capsules](../harness-capsules/SKILL.md): approved stopped golden source,
  purpose overlays, lifecycle and recovery. Never clone a live service as a template.
- [Cursor workers](../cursor-worker/SKILL.md): repository-specific worker routing.
- [Lab-board SSH](../lab-board-ssh/SKILL.md) and
  [Windows access](../windows-vm-access/SKILL.md): selected target-specific access.
- [Foundries](../foundries-self-hosted/SKILL.md) and
  [Hetzner Robot](../hetzner-robot/SKILL.md): factory trust and provider operations.

Public guidance has no live executor. Private site scripts, inventories, frozen
rollback copies, approval verifier/registry and installed controls remain external
dependencies, not completed migrations or permission to operate them. No network,
host, service, physical actuation, external message or monitoring is performed by
loading this package or running its offline documentation tests.
