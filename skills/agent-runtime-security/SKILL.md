---
name: agent-runtime-security
description: Assess separately authorised agent runtime policy, enrollment and approval evidence without confusing tool routing, root authority or PR review.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Agent runtime security

Optional procedural source for layering a runtime tool firewall and audit plane
under the principal's authority, privacy, secret-handling and review controls.
This package is not an approval broker, classifier, policy deployment, credential
resolver, enrollment client or installed enforcement service. No live policy or
host configuration changes when it is loaded.

## Authority before routing

- A runtime allow, omitted prompt, successful flow, tool list, host label, cached
  preference or MCQ is not action authority. Verify the current subject, project,
  exact resource/action, expiry, revocation and replay conditions independently.
- For an already covered project action, verify the live grant automatically;
  do not add another human approval merely because another layer has a prompt.
  A communication or development grant does not cover excluded production,
  credentials, external sends or another account. Inspect the actual grant;
  historical DEV descriptions do not automatically permit or prohibit merging.
- Reuse unchanged integrity/signature evidence only within its actual verifier
  contract. Never cache allow decisions, turn a same-user metadata cache into a
  claimed protected headless boundary or automatically renew expired coverage.
- Runtime approval cannot authorise weakening a security control. Any removal,
  relaxation, bypass or replacement needs the separate explicit posture review
  and scoped approval, even when the control appears redundant or blocks startup.
- Git transport/signing credentials are separate from hardware-backed action
  authority. Use the operator's configured Git wrapper/default route; software
  commit signatures never substitute for root-issued hardware action proof.

## Keep the planes separate

Runtime MCP/native-tool routing, human decision UX, static skill intake, specialty
AppSec scans and PR review/publication are different controls. Do not treat one
as a substitute for another or silently add duplicate reviewers. PR delivery is
owned by the canonical preloop, review and github-pr-submission packages in
agent-working-practices, not by a second set of legacy runtime review helpers.

Keep optional task skills independent. An enrolled site's durable security
boundary must not be casually unloaded, but historical enrollment is not a
universal always-loaded-core requirement. Optional AppSec tools may be loaded for
the selected task only; unloading needs supported host behavior and applicable
authority, and never erases content already read.

Before a separately authorised policy/enrollment change: resolve private canonical
state, review the exact proposed changes and applicable controls, validate/dry-run,
then prove the actual intended allow AND deny paths plus audit/publication and
client reload behavior. Configuration and fixture passes alone are not live
enforcement. Details and historical compatibility limits: [reference.md](reference.md).

Keep actual policy YAML, identity/recipient mappings, enrolled agents, tokens,
hooks, service units, reviewer models/flows and private scripts operator-owned.
Source availability grants no installation, authentication, policy change, paid
review, send, enrollment/offboarding, monitoring or cleanup operation.
