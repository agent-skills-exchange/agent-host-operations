---
name: lab-board-ssh
description: Use verified SSH aliases and bounded connections for authorised lab boards, keeping board identity, credentials, serial transport and physical operations separate.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Hardware lab SSH

Use for board reachability, alias/key verification, multiplexing, helper-host
serial and bounded commands. Reading this procedure grants no host, sudo, board,
factory, flashing or power-cycle authority. A declared development board never
makes another fleet/production unit a development target.

## Inventory and credentials

Use the operator's private registry, bench/asset records and approved live
discovery. Never guess an address or assume a volatile address still identifies
the same board. The [example record](board-registry.example.yaml) is synthetic
documentation, not a live target, parser or credential resolver. Scripts may
still need explicit board/helper overrides; do not imply automatic discovery.

Prefer stable SSH aliases. Verify alias hostname/user/proxy/identity references
against the exact target without printing private keys or unrelated config.
Keep actual registry values, profiles, secret-provider references and paths
private. Resolve only the needed approved credential through the existing scoped
secret mechanism; never request passwords in chat or export all project secrets.

## Access sequence

1. Establish the exact target, requested operation and live authority. Separate
   read-only connection limits from hardware operations and credential changes.
2. Verify board identity and SSH host key through a trusted independent source.
   Reflashing can legitimately change a development host key, but it does not
   authorise silently accepting an unverified replacement. Under the specific
   key-maintenance scope, replace only that host's confirmed stale entry.
3. If permitted for this development target, bootstrap the approved public key
   through the existing password/console route, then prefer key authentication.
   Never copy a private key to the target or infer production credentials.
4. For three or more short commands, reuse a private multiplexed connection
   when its exact host/subject/time binding is permitted. If current pinned-key
   verification is required, use a fresh connection instead; a reused master
   does not reverify a changed key.
5. Prefer one bounded remote command bundle or inspected helper; keep command,
   output, connection and overall execution deadlines explicit.
6. Verify authenticated identity and any required `sudo -n` capability before
   long automation. Capability is not permission. Preserve a quick restore path
   before risky edits and verify once immediately after an authorised change.

## Serial and physical identity

Prefer an existing ser2net helper endpoint over competing direct TTY access. Keep
board SSH and serial transport separate. Record helper host, loopback TCP port,
stable `/dev/serial/by-id/` interface, baud and verified board identity together.
Adapter ports and TTY numbering identify cables, not the board attached today.
Use observed boot/hostname output and device metadata, not stale banner text.

Console UART and programming OTG are different interfaces; an available console
is not a flashing path. Where several debug probes exist, select by verified
serial and target, not enumeration order. Flashing through an established host
path may avoid a human handoff only within the actual development scope.

Keep one logical TTY owner and loopback-only listeners by default. Contention
does not authorise killing another session or restarting a shared service. A
`kickolduser` setting can itself cause takeover and needs the applicable ownership
policy. Store transport configuration with lab infrastructure, not a product repo;
keep runtime traces in private local state.

## Non-negotiables

- Use one bounded inventory observation, not discovery loops. Follow
  [inventory-review.md](inventory-review.md) for what it does and does not prove.
- No unbounded `docker logs` or `-f` streams; bound `--tail`, time window and
  output bytes. A missing helper does not justify unbounded manual pulls.
- Do not enable passwordless sudo, broaden SSH/authentication, change factory
  enrolment or weaken isolation as an automatic access fix.
- A scoped development-board password bootstrap never becomes a fleet default.
- Power reset, probe takeover and firmware writes are separate physical actions;
  [reference.md](reference.md) retains their identification and recovery gates.
