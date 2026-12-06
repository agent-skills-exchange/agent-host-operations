# Agent host operations

Optional reusable host-operation source. Initial slice: the original shared
signed-communications scope contract under [ops-security](skills/ops-security/SKILL.md).
This is not a full migration of host/security operations or an installed authority
service. It never issues grants, verifies signatures, sends messages or grants
permission to operate a host. Other mapped host-operation source remains pending.

Python3.11+ standard library only. Run `python3 -I -B -m unittest discover -s tests -v`.
Run the separately pinned marketplace checker with
`python3 -I -B scripts/validate-marketplace.py /approved/briar-harness-checkout`.
No live account, credential, service, network or hardware operation in tests.

Original contributions GPL-3.0-or-later; reused CI/checker GPL-3.0-only headers
are retained. See LICENSE and NOTICE.md. No installed policy, signer registry,
private account/host settings or source history is included.

Assisted-by: Briar
