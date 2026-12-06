# Read-only host inventory

Use one scoped observation, not discovery loops. Respect signed connection/command
limits. Check the exact host binding and frozen commands; where current pinned
host-key verification is required, a reused multiplexed connection is insufficient.
Do not accept/replace keys or retry a consumed allowance without authority.

Use OS/package records and `command -v` for tool inventory without opening probes,
UARTs or instruments. An absent command on the inspected PATH does not prove it
is uninstalled. Record runtime/dependency incompatibilities; do not auto-upgrade.

USB VID/PID, descriptors and bus indices are not physical-unit/profile/harness
identity. Reconcile cable changes and existing ser2net/probe users under the
approved ownership boundary; do not kill sessions to obtain access. Enumeration
does not establish supply isolation, throughput, backend compatibility or recovery.

Keep dated host facts and evidence pointers in the registry, general procedure
here, and private command output in the task receipt. Report observation separately
from qualification. Authority to inspect is not authority to operate hardware.
