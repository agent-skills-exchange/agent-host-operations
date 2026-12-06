# Worker architecture and operations

The Cursor cloud agent loop sends tool calls over outbound HTTPS to the My
Machines worker. The worker provides repository checkouts and approved local
tools; inference remains cloud-billed. The original architecture used
`api2.cursor.sh`, `api2direct.cursor.sh` and an artifact S3 endpoint, with no
inbound ports. Verify current vendor endpoints and the exact installed version;
do not grant wildcard egress or open inbound services from this documentation.

## Private deployment record

Keep the worker's target host, account/network, VM/CT identity, addresses, resource
allocation, SSH jump/key routes, source template/snapshot and sanitisation proof,
service instances, repo labels/remotes, environment-file ownership, backup job and
restore evidence outside the public package. Record deployment source hashes and
exact optional profile versions. A template's historical origin does not prove
that it is safe to clone today.

## Baseline and optional profiles

Original workers used Docker/Compose, Node, GitHub CLI, uv, BWS and the worker
agent. The historical Node22 baseline is not a current compatibility or security
recommendation; resolve supported runtime/tool versions for the actual worker and
pin the reviewed profile. Keep the workstation's desktop stack and USB/logic-
analysis tools off the baseline unless a specifically authorised job needs them.

Zephyr profiles supplied west/cmake/ninja; Foundries profiles supplied factory
CLI/SSH dependencies. Neither implied cloning project trees or installing a full
Zephyr SDK/Flutter in every worker. Keep heavyweight SDKs on demand. Site-owned
bootstrap/profile scripts are not included here; do not invoke a nonexistent
package script or invent a compatible implementation. Generic engineering
toolchain methods belong to the separate engineering skills collection.

## Template clone sequence

1. Inspect the stopped, scrubbed template separately from the live worker.
2. Clone to an approved collision-free target, with unique hostname/networking.
3. Validate config before boot and regenerate required machine/SSH identity.
4. Provision a target-scoped repository key and separately captured API credential.
5. Configure the per-repository service with its exact label/remote and reviewed
   environment-file permissions. Enable only under the actual host approval.
6. Exercise real work, restart recovery and backup/restore coverage before
   commissioning. Do not infer coverage from a policy or clone ancestry.

Cross-account or cross-LAN routing needs explicit scope. A direct SSH route and
an approved management-console guest-execution route may have different failure
modes; use the supported recovery route rather than widening access.

## Troubleshooting

| Symptom | Bounded evidence |
|---|---|
| Missing from My Machines | Named service's short log window; dashboard self-hosted-agent setting |
| Authentication mismatch | Correct credential type/account and actual installed worker debug command; never print credentials |
| Docker fails in LXC | Identify unsupported isolation feature before requesting any privilege change |
| Wrong repository claimed | Registered remote, job label and checkout identity must agree |
| Service healthy but no work | Check a real admitted job, not just service active state |

The original site copied its bootstrap, dependency installer and optional-profile
files to target hosts. Such sync is a consequential deployment: use the exact
reviewed artifacts and target-owned paths under live scope. This package neither
performs that sync nor embeds live source locations or host inventory.
