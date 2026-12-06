# Infrastructure evidence and bounded maintenance

## Inventory is not authority or monitoring

Load the private agreed minimum scope first, including its explicit account
deferrals. Required-but-deferred is neither assessed nor excluded. Keep accounts,
physical hardware, hypervisor, guests, applications and managed-platform resources
distinct; a list of known servers, websites or DNS zones is not full coverage.
Discovered dependencies outside the agreed estate are proposals, not automatic
scope extensions or permission to access another service. Preserve production
exclusions and all actual access/security gates.

Use the existing canonical asset inventory, vulnerability/advisory register and
backlog, with immutable restricted evidence pointers. No parallel task list,
database, new repository, migration, CI or alert subscription is established by
this method. A remote URL proves neither repository visibility, sync nor retention.
Review manifests/SBOMs for credentials, private package/source names and internal
paths before any authorised import; raw host captures, backups and database dumps
stay outside Git. Expiring CI artifacts are not archival retention.

Assign stable local asset IDs bound to provider immutable IDs where available.
Keep account/parent/deployment relationships and IDs through renames; replacement
is a new asset linked to its predecessor, not reuse of a retired ID. Names, IPs
and DNS are attributes, not sufficient identities. Record missing immutable-ID
support explicitly. Owners/reviewers, purpose and environment are known values or
unknown/unassigned, not promises of another person's time.

Minimum evidence per asset:

- Identity/account/parents, lifecycle, purpose and independently verified DEV/prod.
- Method/source, timestamp, collector/reviewer, completeness/failures, last success
  and immutable evidence pointer; agreed freshness/review dates or unset.
- Installed versus running OS/runtime/firmware, architecture, sources/channels,
  vendor support/EOL/entitlement and actual upgrade path.
- Deployed source revision/image, lockfile/SBOM, exact digests, pinned dependencies,
  provenance and historical deployments, not screenshot identity alone.
- IPv4/IPv6/default/management/preview exposure, routes/upstreams/stores, actual
  access controls and credential references without values.
- Dependencies/impact, constraints/permitted downtime, off-target recovery route,
  backup/restore and rollback evidence.

Enumerate actual guests/containers/services on the approved host and actual cloud
routes, resource bindings, build access and service responsibilities. Separate
managed provider internals/advisories from deployed application dependencies.

## Artifact-bound SBOM and applicability

Use machine-readable CycloneDX JSON or supplier SPDX with its schema/version,
preserving relationships and build provenance. An SBOM supplements the inventory
and finding register; it does not prove completeness, reachability, trust or absence
of compromise. Bind exact asset/account/deployment and artifact/SBOM hashes.
Record direct/transitive packages/PURLs, versions/hashes/licences, collector version,
time/method and exclusions/failures. A source lockfile is not running-image contents.
Distinguish registry manifest/platform digests from Docker config/local image IDs,
with platform/mapping evidence; mutable tags are not identity.

Keep historical deployments/SBOMs, including retired and malicious dependency
history. Deployment/dependency changes need a new artifact-bound SBOM or verified
supplier equivalent. New advisories rematch unchanged SBOMs rather than rebuilding
the artifact. Retain feed/scanner versions/timestamps/raw matches and normalize
CVE/GHSA/vendor aliases, not separate duplicate vulnerabilities. Failed scans,
stale inventory and partial SBOMs are coverage gaps, never clean results.

Link each actionable/unresolved match to the existing per-asset finding. VEX or
non-applicability needs exact artifact/configuration/backport/reachability evidence
and review triggers, not automatic acceptance. CVSS/EPSS alone do not set priority;
consider exploitation, exposure, privilege, business impact, dependencies/recovery.
Agree actual owner/deadline, not an invented SLA. Firewall mitigation does not fix
a package; a new CLI/image tag does not prove the running deployment remediated.
Compromise investigation/credential recovery is separately scoped; patching does
not close an incident. Risk acceptance needs the principal's decision and expiry.

Keep lifecycle active/retiring/retired/unknown separate from evidence state
current/stale/blocked/unknown. Current requires its actual observation and agreed
freshness limit. Missing limits/timestamps stay unknown. A stale positive finding
remains open; staleness is not remediation. Changed software/exposure/support/feed
invalidates affected decisions, not every unrelated passing check. Retain history
and reopen affected findings rather than silently overwrite them.

## Safe maintenance and verified closure

Prepare exact versions/targets, prerequisites, blast radius, downtime, backup/restore,
rollback and legitimate-service tests under live authority. Inspect real unit names
and vendor maintainer scripts: package names do not establish service identity.
A package update can restart VPN/split-tunnel/kill-switch services; that interruption
requires its specific posture review first. Inbound firewall is not outgoing leak
protection. Simulate pinned additions/removals/dependencies and reject drift.
Validate local archive handling before the live step; dpkg does not resolve or
download dependencies, and an APT no-download flag is not universal local-install
proof. A permitted installer command is not permission for another executor.

Record exact before/after state and bounded phase/failure receipts. Root logs stay
restricted while decisive sanitized results are accessible through the existing
record. After failure reconcile effects and resume only the unfinished phase,
preserving consumed limits/signed originals. Do not replay completed updates because
a later phase failed. Cancelled authentication is not an installation attempt or
permission to retry through another surface; follow the principal's actual retry
direction. Preserve same-major ABI/tool bytes where required, actual entrypoints,
default runtime and absolute-path consumers. Recovery copies belong outside active
runtime paths; retirement is not disk deletion. Daemon-reload does not restart a
process or change its loaded environment.

Close only on actual deployed/running-version and legitimate-service evidence,
including required restarts/reboots. CLI smoke is not full integration, an HTTP
redirect/error is not application acceptance, an active VPN is not a leak test,
boot enablement is not reboot proof, and retained files are not tested restore.
Mitigation retains residual risk/review date; non-applicability has exact evidence.

Provision records identity/parents/support/backup/exposure/advisory responsibility
before claiming coverage. Changes link approved findings/batches and observed
deployment. Retirement separately identifies consumers/retention, removes only
authorised obsolete routes/DNS/bindings/credentials/access, reconciles actual
provider resources/billing and preserves backups/history. Prove removal without
disrupting shared users; tombstones do not erase unresolved historic exposure.

## Monitoring must be explicitly commissioned

Agree target IDs, read-only collector and least-privilege access, feeds, deterministic
schedule/cadence, freshness thresholds, alert destination/reviewer, response/escalation,
exception review, retention and stop mechanism; keep unset until agreed. No jobs,
subscriptions, alerts, permissions or model timers are enabled by documentation.
Use explicit supported timing, not model polling or speculative readiness loops.

Prove one asset and advisory-to-artifact decision end to end before scaling, without
delaying separately authorised urgent containment. Tests should include new advisory
against unchanged deployment, upgrade invalidation, vendor backports, stale/failing
collectors and actual agreed-recipient alert receipt under send authority. A
screenshot baseline or synthetic fixture alone is not operational acceptance.
