---
name: kill-switch
description: Assess a dry-run-only local dead-man switch and use separately authorised generic process-selection or graphical sudo helpers without claiming a deployed security boundary.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Kill-switch source and recovery limits

Optional source, not a live safety controller or permission to stop programs,
disable networking, elevate privileges or shut down a laptop. The source-site
guard/watchdog remain private and dry-run-only: user units and writable source
are not a root-owned enforcement boundary. Do not remove the dry-run drop-in,
arm live or install/change service, key, sudoers, PAM or polkit policy from this
package. A separately approved design and controlled target-laptop drill must
prove NetworkManager, logind, key-return cancellation and a usable abort UI first.

## Preserved design

Intended trip: allowed hardware key absent after debounce; cease selected local
AI processes with SIGTERM then SIGKILL; attempt soft secret-agent lock; turn off
networking through the user's existing session rights; sync; standalone abort
dialog; poweroff only if not cancelled. No passwordless root trip fallback.
Cancellation affects poweroff only: stopped AI and networking do not automatically
return. Actual key presence is not principal identity, delegation or ownership.
No disk wipe, shred or LUKS destruction; cloud agents are not USB-gated.

Private key serials, routine signing public key/fingerprint, HMAC/nonce state,
installed guard/watchdog, privileged restore/disable helpers and installers stay
operator-owned. Do not invent replacements or widen their allowlist through an
environment variable. Details: [reference.md](reference.md).

## Reusable code supplied, not automatically executed

- [scripts/kill_ai.py](scripts/kill_ai.py): actual same-user live executable-image
  matching and PID rechecks, with optional dry-run. No authority verifier; caller
  must establish exact action scope first. It is not a general all-agent killer.
- [scripts/sudo-gui.sh](scripts/sudo-gui.sh) delegates to
  [scripts/sudo-askpass-gui.sh](scripts/sudo-askpass-gui.sh): fingerprint-first
  graphical authentication with same-PTY execution and cancellation cleanup.
  Authentication is laptop login, not a YubiKey PIN or action-bound grant.

The operator's fingerprint-first policy remains binding: do not force password
mode or fall back after failure/cancel without the principal's explicit request.
Clear an inherited method override for the selected authorised invocation rather
than changing global environment or sudo/PAM policy. A usable existing sudo
timestamp may skip new authentication; it is not fresh hardware approval.

The helpers are source-only. Loading the skill does not import/run them, install
paths or switch callers. Isolated tests mock sudo, GUI and process signaling; no
real sudo, hardware presence, network shutdown, secret lock or poweroff is tested.
