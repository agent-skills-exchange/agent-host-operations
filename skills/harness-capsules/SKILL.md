---
name: harness-capsules
description: Plan isolated purpose-specific LXC or VM workloads from a verified minimal golden source, with explicit dependencies, authority and recovery gates.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Harness capsules

Use for a new isolated harness/service instance, golden-template clone or service
migration. This package supplies procedures, not a provisioner, authority verifier
or deployed broker. Actual host transport, approvals and inventory remain with
the operator; loading this skill grants no permission to operate them.

## Source and isolation

- Prefer the operator's verified minimal golden baseline plus a purpose overlay.
  Select a full OS image only for a concrete compatibility/support requirement.
- Controlled-known toolchains may fit an unprivileged LXC. Hostile,
  kernel-sensitive or insufficiently isolated workloads need a VM.
- Select by host and verify that host's stopped, protected, networkless source.
  A template name or flag proves neither content nor identity. Never transfer
  IDs, content/configuration hashes or attestations between hosts.
- Keep the golden source unchanged, non-nested and credential-free. Do not clone
  a live service, personal memory, usable passwords, host keys or login state.
- Size CPU/RAM from observed use plus bounded headroom. Thin disk allocation is
  a ceiling, not consumed capacity; do not shrink filesystems for appearances.

## Instance flow

1. Select the target, isolation class and exact host-local golden identity.
2. Render a content-addressed, collision-safe stopped proposal and obtain the
   action-bound infrastructure approval. Recheck collisions before execution.
3. Create side-by-side, stopped, with automatic boot disabled. Validate config
   before boot; keep the old service available.
4. Bind one versioned dependency profile: bootstrap services, exact resolved
   package closure, staged binaries, container image digests and source locks.
   An unavailable pin fails closed; do not silently upgrade.
5. Apply only that profile. Prefer inspected offline inputs; separate read-only
   build inputs from work/output paths. The original baseline used Python3.12;
   choose and verify the actual target baseline rather than assuming it.
6. Add network, nesting, keyctl or mounts only under reviewed workload-specific
   authority. These broaden isolation and belong only in the purpose instance.
7. Add per-instance credentials through their separate approval and encrypted
   delivery path, never by inheriting them from the golden source.
8. Prove real workload, bounded evidence export and restart/recovery. Record
   source and actual pre/post-restart inventories; use synthetic test data.
9. Cut over only after the actual acceptance gates. Keep rollback until current
   backup, scheduled-run and isolated-restore evidence is established.
10. Retire only under destructive-action authority and successful completion.
    Remove stale future backup membership, not historical archives unless
    deletion is separately approved. Failed candidates remain stopped/retained.

## Collaboration and credentials

Choose memory explicitly: none, ephemeral local, dedicated durable local, or
narrowly connected dedicated external memory. No shared/personal memory or raw
chat transcripts in reusable capsules. Do not copy workstation authentication,
generic repository credentials or personal state into guests. No autonomous group
posting, direct core-harness mutation, commit or push.

Keep the machine-account credential/client on the trusted operator workstation,
with least-privilege per-instance scope and bounded token lifetime/renewal.
Read-only credentials cannot create secrets. Use separately approved masked
capture, restrictive file ownership and content-blind exact-project lookup;
deliver only approved instance secrets as guest-bound encrypted credentials.
GUI approval stays on the operator workstation; headless execution still needs
independent action-bound verification, not removal of the approval gate.

Export bounded patches, build/test evidence and sanitised structured lessons.
Promotion into a core harness remains separately reviewed. Use scheduled backup
coverage normally, not a snapshot after every edit. See [reference.md](reference.md).
