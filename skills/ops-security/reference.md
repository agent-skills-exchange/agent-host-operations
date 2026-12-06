# Shared desktop communications scope contract

The original helper validates the schema, exact adapter-supplied resource,
desktop subject string, UID, workspace, frozen executor/dependency hashes,
verifier identity, signature namespace, non-transferability/non-delegability,
validity interval and safe nonce. The original maximum interval remains24hours;
this is an existing contract limit, not a new task quota. No automatic renewal.

Its `validate_contract` returns expiry and nonce or raises `Denied`. Hashes and
resource parameters are supplied by the actual trusted adapter. The helper does
not verify cryptographic signatures, registry revocation, key custody, network
recipients, replay reservation or semantic content. An arbitrary caller can
invent matching inputs: matching them does NOT authorise execution.

Adapters must separately verify live signature/registry/expiry and exact target,
bind installed source and dependencies, reserve an operation before egress and
recheck after credential resolution/transport initialization. Unknown, changed,
consumed or ambiguous operations stop; no unapproved fallback. Runtime custody,
local ledger isolation and host controls require their own qualification.

The literal desktop subject is retained for compatibility; it is not an
authenticated agent identity. Local UID/workspace cannot distinguish hostile
same-user processes. This source is not an off-host/headless trust boundary,
does not enable other transports and does not issue or transfer any grant.
Tests are offline synthetic contract checks, not real approval or sending proof.

Python3.11+ standard library; no dependency install, service or credentials.
Preserve exact source hashes at adoption: changing an executor/dependency
invalidates old frozen grants. A fresh explicit grant is needed for changed
source; never edit a signed proposal or silently re-sign it.

Assisted-by: Briar
