# Source qualification

## Board and Windows access source

Lab-board SSH and Windows VM access have complete bounded static inspection and
accepted scanner decisions, both with `needs-review` recommendations. Ten MEDIUM
findings remain visible: five sudo references in lab guidance, three public
cross-skill links and two sudo references in Windows guidance. Source review
confirms the links are public optional-owner references, not private enumeration;
sudo mentions describe existing capability checks, narrowly reviewed policy or
prohibit new grants. No privileged action occurs during loading or source tests.
These are reviewed source interpretations, not a clean-scan or runtime approval.

Windows access retains the actual explicit-target stdin helper unchanged. Its
caller must verify authority/target/known-hosts, impose an overall deadline and
output limits, and check native PowerShell failures explicitly. Offline mocked
transport tests do not establish live Windows behavior or cleanup. Private board
registry, access records, credentials, host keys and device identities stay private.

The combined package passes26 offline tests, six manifests and18 rejection cases.
Actual CI, protected merging and fresh remote recovery remain delivery gates.

## Earlier documentation packages

Three optional documentation packages passed bounded static checks with
complete inspection and no findings: harness-capsules, cursor-worker and
browser-authenticated-research. This is not live host, runtime, credential,
browser, deployment or installation acceptance. No provisioner or broker
is shipped. Site-owned wrappers and private operational state stay private.

Other mapped host operations remain pending. A separate NixOS guidance
candidate is held: its public cross-skill link triggers one MEDIUM finding
and an external-reference caveat. It is not included or waived here.

Offline documentation/contract tests and pinned manifest checks do not
prove platform support. Real operations require their actual independently
verified authority and acceptance evidence.
