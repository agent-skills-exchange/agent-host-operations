# Backup evidence and configuration boundaries

## Private configuration record

Keep actual Vorta/Borg versions, repository URI/encryption mode, SSH endpoint and
port, profile/source paths, schedule/prefix, exclude list, keyring reference,
database/log paths, inhibit hooks, network-interface policy and current recovery
evidence in operator-owned records. The package supplies no live repository,
secret resolver, sleep-inhibit script or backup configuration. Private source
hooks stay private; do not call fictional package replacements.

## Connection-loss diagnosis

| Candidate cause | Evidence needed |
|---|---|
| Default-route change | Job timestamps correlated with NetworkManager/carrier/route events and actual selected route |
| Suspend/sleep | Power-management events during the failed job, not just an old inhibitor configuration |
| Long remote check | Actual running duration and bounded check scope; a multi-hour path interruption is not corruption proof |
| Idle NAT | Actual idle timeout/path evidence; keepalive configuration alone does not establish cause |

The original site observed a tether taking the default route near a failed long
check. That is a historical lesson, not a live diagnosis of another workstation.
Inspect a small relevant journal window and current `ip route`/named connection
properties; do not dump unrelated network inventory or repeatedly probe.

Mitigations require their own scope: splitting profiles, reviewed SSH keepalive
settings, an identified secondary connection's never-default/route metric and
proven sleep-inhibit lifecycle. The historical example used 15-second SSH
keepalives with240 retries, not an overall job deadline. Do not copy timing or
interface metrics as universal values, disconnect the active path or silently
change global network policy. IPv4 and IPv6 routing need separate verification.

## Excludes and recoverability

Source excluded regenerated caches, node_modules, virtual environments, build/
target outputs, shared-state/download caches and large generated disk images,
plus high-churn editor/browser caches. Every exclusion must be reviewed against
the actual recovery need. A directory name is not proof its contents are safely
regenerable; generated images can contain irreplaceable state or credentials.

The source also excluded `.git`, leaving local-only history at risk. Do not carry
that site policy forward as a generic safe default: verify unpushed branches,
local commits, remotes, object recovery and source availability first. Keep
working trees and all required recovery material. Public guidance neither changes
the live excludes nor certifies the historical policy as complete.

## Read-only metadata queries

For the historical schema, an approved read-only SQLite connection can inspect:

```sql
SELECT p.id, p.name, p.validation_on, s.dir
FROM backupprofilemodel p
LEFT JOIN sourcedirmodel s ON s.profile_id=p.id;

SELECT id, start_time, end_time, returncode, subcommand
FROM eventlogmodel
WHERE subcommand='create' ORDER BY id DESC LIMIT 8;

SELECT name, time, round(duration/60.0,1)
FROM archivemodel ORDER BY time DESC LIMIT 8;
```

Use the operator's exact database path with `sqlite3 -readonly`, respect WAL
state and verify the installed schema first. Profile/source/archive names are
private metadata; return only the named task's minimum fields. Never update the
database as a diagnostic or infer completed repository integrity from rows alone.

For live process evidence, match the exact expected Python/Borg create argv
prefix for the installed package in one bounded observation. Do not inspect
`/proc/*/environ` or print complete command lines. A wrapper, stale log or empty
process-name match does not establish a running or completed backup.

## Start, result and validation

The historical CLI used `vorta --daemonize` and `vorta --create PROFILE`.
Resolve the exact profile from private configuration; do not run these commands
merely because this package is loaded. A daemon launch must be validated before
requesting work. Do not restart a live daemon or stack competing jobs as a retry.

Verify whether first-run success is required before scheduling and how jobs for
the same repository serialize. A missed-schedule setting is a configuration fact,
not evidence that a job ran. Use supported completion events or separately
authorised monitoring; no autonomous polling is implied.

For Borg1.2, exit0 denotes success,1 warnings and2 errors. Inspect the actual
warning/archive result: warnings are not automatically a good archive, and a
created archive is not a restore drill. Record version-specific semantics rather
than applying them blindly to another Borg release.

Long repository checks need a stable execution path, bounded scope and an agreed
integrity/restore plan. A failing connection never authorises repair/recreation,
turning validation off, deleting archives or weakening encryption. Preserve
existing archives and private recovery material. A plan or configured backup job
does not prove an independent usable copy or current restore acceptance.
