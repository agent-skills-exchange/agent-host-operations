# Approval display, signature workflow and secret custody

## A compact literal display is not authority

The supplied approval_presentation.py reads an already validated proposal plus
an expected SHA256 and renders a literal brief/details view. It rejects symlink/
non-file input, byte drift, duplicate JSON fields, missing authority/presentation
shape, missing/untimed expiry, absent/too-many risks, control characters, bidi
overrides and oversized briefs. Fresh severity is yellow or red, default red,
not automatically green. Display severity does not classify or authorise an action.

Existing display limits are180 words,1600 characters,24 line breaks and a2MiB
proposal input. They are renderer bounds, not project/workload/review quotas.
Aim for a readable short brief with action/material delta, who/project/host/target,
permitted activities, local expiry, real limits/exclusions and one to three risks.
Full hashes/nonces/bindings remain in complete inspectable JSON; never truncate or
hide a material scope change to fit. Rewrite only unsigned proposals.

The current helper formats Europe/London local time explicitly; it is not an
automatic locale selector. Python timezone data is required. GTK3/Gdk/Pango are
loaded only for display. Literal set_text widgets and static CSS prevent brief
markup interpretation. Screen-fit checks fail closed; preview has no approve
button. Cancel, unavailable GTK/display/monitor and an unreadable brief cannot be
a successful review. Return0/Enter/GUI approval is only a display response.

The helper does NOT verify cryptographic signatures, principal identity, semantic
completeness, revocation, actual current expiry, trusted key registry, ownership/
mode, allowed proposal location, replay or caller scope. Caller-supplied digest
does not establish trusted provenance. File check/open is not atomic anti-race
protection; the original verifier/executor must own its snapshot/rechecks. It is
not a signer or safe execution permit, and cannot replace the private GUI verifier.

## Actual hardware approval remains external

The private canonical signer verifies proposal schema/location/canonical digest,
registered signer/namespace/nonce/scope/timestamps/revocation registry and exact
snapshot. The review click precedes the canonical site-owned touch prompt; recheck
bytes/validity after review, sign immediately with the registered touch-only
hardware key, then independently verify the detached signature, original and time.
Never overwrite/reuse an output signature. The executor verifies again and checks
its exact action binding and live prerequisites before acting. No automatic sign
or execute; ordinary GUI click is not proof. Terminal signing is explicit recovery
only under the actual policy, not an unattended fallback.

Routine hardware actions are touch-only: never request/test/cache/infer a PIN or
passphrase, enumerate agent identities to diagnose a file-backed signer failure
or replace the fail-closed guard with askpass/software signing. An unexpected
prompt stops the write. Laptop sudo authentication is a separate mechanism.
Dynamic Zenity paths need --no-markup, not merely carefully chosen wording. Any
rendering warning invalidates readable-review evidence even if signing succeeded;
preserve the receipt, correct the cause and obtain a new correctly displayed
approval. Never edit signed bytes. These procedures do not run the private signer.

Any removed/replaced security directive is a posture change, even if an outer
boundary seems sufficient. Explain exact threat, failure, alternatives,
compensating controls, new attack surface, residual risk, rollback and live
validation before the principal's specific approval. In nested isolation do not
enable nesting, privileged conversion, broad capabilities, network or weaker
AppArmor/seccomp just to make a unit start. Guidance and tests grant no waiver.

## Single-item secret resolution

Distinguish authority signer from resource authentication credential. A hardware
approval key is not automatically enrolled for SSH; a successful login record
or failed name lookup does not prove current authority, capacity or credential
loss. Use the existing target-specific route and approved Git wrapper, not an
alternate identity/cache or broad credential search.

The operator's canonical single-item resolver and private names/IDs map remain
external. Names metadata is not vault discovery. Select only independently reviewed
item/project/key IDs, validate exact returned bindings and keep values in protected
plumbing, out of source, chat, logs, history and argv. Do not list decrypted secrets,
export a whole project or filter values after bulk retrieval. A required upstream
secret-agent denial/error cannot fall through to another provider. USB-presence
cache is neither hardware action proof nor malware isolation.

A shared metadata/token-file error does not tell which file failed or establish
revocation/verifier failure. Make one bounded metadata-only comparison of prior
successful consumer/interpreter, canonical/installed resolver hashes, documented
overrides, map/token ownership/modes and failure phase. Ask for reviewed item IDs
when enrollment is incomplete, not secret recapture. Do not inspect decrypted
caches or historical secret-bearing logs. Unknown evidence remains unknown.

An official identifier-only SDK can be distinct from a CLI that additionally
retrieves values. Verify actual schema, constrain to approved project/exact key,
require one match and release only that binding. Real token use, dependency setup
and enrollment still need live scope. The historical map contract was user-owned
regular0600/no symlink with duplicate/drift rejection and preservation of existing
bindings; use the actual supported version. Map enrollment, a synthetic resolver
test and a successful fetch prove neither downstream permissions nor task delivery.

## Offline recovery and integrity

Break-glass creation/handling/testing/storage belongs only in the defined offline
recovery environment, never routine desktop/agent/CI/browser/terminal use. Hardware
presence or touch does not change that. If recovery material enters normal use,
freeze consequential dependent-chain actions and follow the incident owner; do not
mint temporary trust from that chain. Clean out-of-band rebuild/revocation and
separate routine/recovery verification need the principal's explicit closeout.
Do not independently rotate/delete loaded identities from a documentation task.

Only the human principal/hardware root and independently trusted recovery route
belong in the trust kernel. Agents, memories, skills, local network/hosts, bridges
and ordinary bearer/SSH credentials cannot mint root authority. A local touch
daemon is UX, not a hostile-host boundary. Off-host verification/admission remains
unimplemented until separately proven, not deployed because source exists.

Use the approved release's signed original and exact source identities, not an old
hard-coded SHA or agent attestation. Compare installed owner/projection hashes
and independently inspect through a trusted device/route where required. A local
match proves neither host integrity, remote publication, active-chat adoption nor
runtime enforcement. Preserve original incident and exception history privately;
old signed exceptions do not transfer to a new candidate.
