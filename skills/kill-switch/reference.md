# Dead-man design, supplied helper limits and private recovery

## Threat and current acceptance

A local absence switch aims to reduce time for an attacker using an unlocked or
snatched laptop. It cannot defeat an attacker with root and time, prove ownership
from an inserted key, handle coercion or stop cloud sessions via USB. Removing
the physical key is an operational responsibility, not a software identity check.
Unsaved buffers may still be lost even with graceful termination and sync.

Current source-site defaults include absence debounce, an abort countdown and
dry-run logs. The guard itself pins dry-run: editing an environment variable or
drop-in is not live arming and is not authorised here. A user service/watchdog can
be stopped, masked or replaced by the same user; RefuseManualStop is not an
effective trust boundary. A watchdog narrows some accidental stops but does not
make the design root-owned. Do not copy historical checklist ticks as current
hardware acceptance or enable a watchdog during diagnosis.

The trip must operate without an agent, editor MCP, online secret store, memory
service or external security directory. Intended sequence: key absence, selected
local process termination, optional soft lock, local-session network-off, sync,
standalone key-gated cancellation and local-session poweroff. No new passwordless
root networking/poweroff privilege is part of the current design. Missing local
session authorization can prevent the intended net-off/poweroff: only a controlled
future target drill can establish those outcomes. An abort UI failure or uncertain
presence was intended to fail closed, but this public source does not implement
or qualify that controller. Cancel does not restart AI or restore networking.

## Private disable and recovery contract

Private disable requires the registered routine hardware signing key, current
allowed-key presence, explicit desktop decision and fresh touch-bound signature.
A backup presence key is not automatically the routine signer; ordinary software
Git keys, cached approval or recovery/break-glass credentials cannot replace it.
Presence probes pin the actual ykman executable and allowlist rather than trusting
caller PATH/environment to nominate another key. Root helpers check invoking
identity and ownership of the supplied agent socket; the signing public key is
root-owned, not a user-selected path. Do not inspect agent identities to diagnose
a touch failure, ask for a hardware PIN or substitute an askpass helper.

The historical root helper verifies that signature before minting an HMAC disable
token. A root-only revocation nonce prevents replay after clear; re-signing reuses
the nonce so a failed replacement cannot unexpectedly re-arm an existing disable.
The token is intentionally indefinite until explicit re-enable/clear, not a short
pause that expires into an unexpected trip during maintenance. Preserve that
contract; do not describe it as a time-limited authorization grant. Invalid or
forged disable files are not valid disable tokens. Clear/re-enable and restoring
networking each require their actual live authority and key checks.

No HMAC secret, serial, signing key, token fixture or private installed state is
shipped here. Do not infer this public helper subset can disable, restore or arm
the private controller. The real private recovery runbook remains required.

## Installer and posture boundary

The private installer copies privileged helpers/policy from a user checkout. A
pinned routine-key fingerprint authenticates that key, not every installer/payload
byte. Review clean trusted source immediately before an explicitly approved
installation; repository-local hashes are not an independent trust anchor. A
repository merge never performs installation. A pre-existing broad polkit rule
is a reason to stop, inspect and seek its exact authorised disposition, not to
delete it automatically or blindly overwrite policy. Retain the current narrower
per-account helper grants and no direct trip privilege.

A future root-owned system-service design needs an explicit before/after review
of threat, failure, alternatives, compensating controls, new attack surface,
residual risk, rollback and live tests without boot loops or an inaccessible
abort dialog. No design, installer, sudo/PAM/polkit grant, enablement or live drill
is added in this source migration. Existing dry-run-only restriction remains.

## Actual process helper behavior

kill_ai.py matches executable images under its explicit Cursor installation/agent
roots, not arbitrary argv substrings. It excludes self, parent, init, zombies,
foreign-UID and deleted images, then rechecks each PID before TERM/KILL. This
reduces incorrect selection but is not atomic pidfd identity binding: a race can
remain between a recheck and signal. Process enumeration failure can return an
empty set; that is not proof every intended worker stopped. Returned PIDs are
selected IDs, not evidence that each signal succeeded. Permission/process-loss
exceptions are swallowed. A caller needs independent actual stop evidence and
must not assume all AI products or differently installed versions are covered.

The helper defaults to real signaling when called without dry_run=True. Importing
it does not signal, and it has no command-line main, but it contains no authority
or hardware gate. Do not call it against real processes in source tests or merely
because a public skill describes it. Tests patch process roots and signal calls.
The optional soft lock finds the existing operator-owned secret-agentctl below
the user's tool tree and invokes lock with a five-second timeout; it does not
ship that executable or verify its provenance. Missing/error results are soft,
and lock:rc is only a return code, not independent secret-lock acceptance.

## Actual graphical sudo helper behavior

sudo-gui.sh resolves its sibling wrapper and preserves arguments. The wrapper
defaults to fingerprint; a valid non-TTY sudo timestamp can use the existing
cache without a new dialog. That is existing sudo/PAM policy, not hardware-root
action approval. If authentication is required, sudo -v and the target sudo -n
run on the same PTY for tty-scoped timestamps, with percent-q argument quoting
and a marker handshake before releasing the target. An arbitrary command or
credential-bearing argument may appear in the dialog/process list: callers must
not pass secrets through argv or treat this as a secret capture surface.

Fingerprint UI is Cancel-only. Cancellation/close, authentication failure, timeout
or interrupted wrapper attempts to terminate its auth process group without
invalidating unrelated sudo timestamps or silently calling pkexec. The configured
fingerprint timeout accepts1–300 seconds; it bounds authentication/dialog waiting,
not the eventual target command. Caller must impose the target's actual deadline,
output bound, exact scope and recovery. Cleanup uses ps/setsid/procps observations,
so these isolated regressions do not prove every live PAM/process race is closed.

Explicit password/chooser modes and askpass compatibility remain in the supplied
code. They are NOT automatically authorised alternatives: fingerprint-first site
policy forbids selecting them or falling back after failure unless the principal
requests that path. An inherited method override must not silently change the
chosen route. sudo -A can return only a password string, not perform fingerprint
authentication; the wrapper's same-PTY route is different. Never ask for a YubiKey
PIN to repair laptop login. The code displays command detail but is not the
hardware action-approval verifier; do not use its GUI as action-bound proof.

Executable code remains behaviorally unchanged from the private donor; only a
personal dated comment is omitted from the public sudo wrapper. Original helper
tests use fake sudo/zenity commands and temporary process/PTY fixtures. They prove
argument survival, same-PTY routing, cache semantics, cancellation, timeout,
interruption cleanup and no automatic pkexec fallback—not live fingerprint/PAM,
permission enforcement, shutdown safety or a complete kill-switch.
