---
name: cursor-worker
description: Plan and troubleshoot Cursor My Machines tool workers with explicit host, repository, credential and isolation boundaries.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Cursor My Machines worker

Use for worker provisioning/recreation, baseline profiles, template clones or
worker authentication/service/health diagnosis. This is not laptop IDE Remote
Control, an Enterprise Self-Hosted Pool, a GitHub Actions runner or a way to move
inference off Cursor cloud. The worker runs tool calls; cloud inference is billed.

This package contains procedures only. Site bootstrap/install/profile scripts,
service definitions, target inventory and credentials remain operator-owned;
no bootstrap executable or working deployment is claimed here.

## Route work deliberately

- Use the interactive workstation for displays, USB benches, desktop approval,
  secret capture and other human/device-local tasks.
- Use an always-on worker with the authorised LAN/account reach needed by the
  job. Access to one account or network is not authority over another.
- Keep compute-heavy VM workloads separate where contention affects service.
  Match the registered repository label/remotes to the actual job; a request for
  repository A must not operate on repository B's checkout.
- Keep a separate checkout and service instance per registered repository.
  Instance labels, SSH routing, host keys, addresses and service names are private
  configuration, not defaults supplied by this skill.

## Provision/recreate

1. Verify the named target, resource sizing, account boundary and live approval.
   Prefer a separately sanitised template clone; never convert a live worker to
   a template, because conversion stops it and may preserve credentials.
2. Verify template source/scrubbing and collision-free clone identity. Preserve
   existing production workers; assign unique networking and host identity.
3. Regenerate host keys when required, provision a narrowly scoped repository
   deploy key separately and verify the source checkout/registered remote.
4. Apply the reviewed worker baseline with site-owned automation. Keep desktop
   Gtk/audio/MCQ stacks and bench tooling off a headless baseline. Add heavy SDKs
   only when the job requires them; use versioned optional profiles.
5. Capture the authorised worker API credential through the trusted secret path,
   not chat. The original service used a root-owned environment file with group
   read access (0640); verify the actual least-privilege user/group and path.
6. Configure a per-repository service using the installed worker's supported
   command and unique label; verify exact tool/CLI compatibility before enabling.
7. Prove service health, dashboard registration, selected repository, actual tool
   work and recovery/backup coverage. A running service is not workload proof.

Docker inside an LXC may require nesting/keyctl. Review that isolation reduction
and actual workload need before changing features; do not silently enable them
to clear an error. For Linux CI, prefer job toolchain containers over installing
project SDKs on a separate runner host. See [reference.md](reference.md).
