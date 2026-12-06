---
name: framework-borg-vorta
description: Diagnose and plan Borg/Vorta workstation backups with stable SSH routing, bounded validation, explicit retention and independently verified recovery.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Borg / Vorta workstation backups

Use for backup profiles, excludes, SSH path stability, first-run scheduling and
diagnosing Connection closed/Broken pipe. The retained package name identifies
its original scope, not a configured machine or live backup target. Loading the
skill grants no backup, restore, prune, repair, key or network-change authority.

The source described Vorta0.8 with Borg1.2 and SSH remote storage. Those are
historical version observations, not current installation recommendations or
compatibility with Borg2. Verify the actual client, engine and database schema.

## Non-negotiables

- A Vorta check-failed/connection-closed dialog is not proof of corruption.
  Do not recreate the repository or run `borg check --repair` from that symptom.
- Keep the SSH network path stable during long create/check jobs. Hotplugged
  tether/dock interfaces can change the default route and break a live session;
  keepalives cannot repair a changed path. Consider suspend/sleep separately.
- Do not silently disable validation or re-enable an impractical automatic full
  check. Agree a bounded validation/recovery plan, including a stable host where
  appropriate, while preserving required integrity checks.
- Passphrases stay in the approved keyring/secret provider. Never read or print
  process environments, credential lookups, passphrases or key material for status.
- Source availability is not a successful backup. Verify completed archive,
  warnings, retention and an actual authorised restore test independently.

## Workflow

1. Select the explicitly authorised private profile/repository and current
   version/settings record. Keep source paths, archive prefixes, SSH aliases,
   remote accounts, schedules and hook locations out of public configuration.
2. Observe named profile/archive metadata and exact live Borg process identity
   once. A broad `pgrep -f` can match the inspecting shell; verify actual argv
   prefix and report only bounded non-secret PID/subcommand metadata.
3. If a connection closed, correlate the job window with route/carrier changes,
   sleep and current path. A plausible route explanation is not proof until
   timestamps agree. Check archive listing/creation separately from integrity.
4. Review split source profiles, regeneration excludes, sleep inhibition and
   route stability before changing settings. Preserve local-only Git history,
   unpushed work, required source and recovery material; a remote is not assumed
   to contain every local commit.
5. Start only the named profile under its actual scope. Verify daemon readiness
   once; use completion/events or explicitly approved monitoring, not model
   polling or fixed sleep guesses.
6. Confirm scheduling after the first real successful archive. The historical
   Vorta version did not schedule an uninitialised profile; jobs sharing a
   repository were serialised. Verify those behaviors for the installed version.
7. Record result, warnings, archive identity and gaps. Prune, deletion, repository
   repair, restore-overwrite and key changes are separate consequential actions.

See [reference.md](reference.md) for diagnostic evidence and private dependencies.
