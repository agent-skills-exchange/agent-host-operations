# Capsule lifecycle evidence

## Golden-source record

Keep host-local template ID/name, stopped/protected/onboot state, unprivileged
status, resources, OS/runtime, network/features, attestation path and hashes,
content/configuration digests and scheduled backup coverage in a private record.
Verify current content by the attested build method. Check sanitisation of host
keys, machine identity, passwords, credentials and personal homes before cloning.
Do not treat a historical successful attestation as current operational proof.

The original site's validators, approval-receipt formats, anti-replay ledger and
atomic ledger writer are private control implementations, not shipped here.
An operator must supply and qualify their actual authority mechanism. A proposal
or receipt is inert evidence, not an execution permit or reusable bearer grant.
It must bind the exact digest from an independently authenticated channel.
Check single-use availability before execution, atomically record consumption
before the action, and verify consumed state afterwards. A validator alone cannot
append a consumption record or implement Proxmox transport.

## Existing-service migration

1. Audit current commit/dirty state, package/runtime versions, disk use, listener
   policy, service hashes, credential paths and recovery coverage. Keep metadata
   and digests only, not secret values or raw application data.
2. Create a collision-free stopped clone of the verified target-local golden
   source. Preserve the old service live while the replacement is prepared.
3. Size measured workloads with bounded headroom. Pin the complete transitive
   dependency closure, bootstrap services, external binaries, source and images.
   Top-level version pins alone do not prove reproducibility.
4. Docker/Supabase-style workloads may need nesting/keyctl. Diagnose and review
   the isolation change before enabling it, never as an automatic failure fix.
5. Transfer exact source through the approved management path as a Git bundle;
   do not place repository credentials in the guest. Build with synthetic data,
   not production/hosted state.
6. Provision separately approved per-instance tunnel/application credentials.
   Prefer encrypted systemd credentials; no secret values in proposals/evidence.
7. Validate loopback origin, LAN-negative probes, external access redirect,
   authenticated human acceptance, restart/reboot recovery and exact source SHA.
8. Activate tunnel/DNS and automatic boot only under the accepted cutover plan.
   Verify only one active transport consumer, durable idempotency and rollback.
9. On failure, restore the old live service and stop the candidate with automatic
   boot disabled. Do not change providers, backup or credential scope incidentally.
10. Keep rollback until scheduled backup and isolated restore are proven;
    retirement has its own destructive-action gate.

## Failure and resume rules

- Fail at the first failing lifecycle step; claim no later-stage evidence. Keep
  stopped candidates and truthful failure attestations rather than inventing
  successful result records.
- Evidence export is part of acceptance, not optional bookkeeping. A workload
  that built but could not export its evidence is not a completed lifecycle.
- Resumes bind original proposal, actual failed attestation and retained state.
  They need fresh authority where the previous single-use approval was consumed.
- Noninteractive guest execution may not resolve runtimes from an interactive
  PATH. Verify absolute runtime paths before retrying; do not assume installed
  means executable through the selected management transport.
- Inventory must be captured after provisioning and again after restart. A
  saved pre-provision snapshot cannot attest to a provisioned workload.
- Define readiness bounds and rollback stop syntax before activation. A failed
  deadline causes rollback. A changed bound requires a reviewed correction, not
  unchanged retries or a fabricated successful attestation.
- Success requires the actual ordered lifecycle, independent build/export/restart
  evidence, matching inventories and required final disposition. Distinguish
  temporary test retirement from service migrations that retain a rollback guest.

## Approval boundaries

Keep infrastructure, credentials, external sends, Git publication, semantic media,
broader privileges, cutover and destructive retirement independently scoped.
No proposal or installed guidance grants these permissions. Headless/automated
operation does not remove independent signature, expiry, revocation or recipient
checks. Preserve content-free audit records and recovery evidence.
