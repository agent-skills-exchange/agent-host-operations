---
name: browser-authenticated-research
description: >-
  Researches websites that require login by opening a browser for the
  user, collecting gated content via Bitwarden autofill, exports, or
  pasted text…
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Browser-authenticated web research


**Need-band:** freedom — gated research without leaking secrets to chat.  
Gather information from **login-gated websites** when unauthenticated HTTP/API
access is insufficient.

**Core constraint:** The agent does **not** hold the user's session. the user logs
in in **their browser** (typically **Bitwarden** autofill). The agent structures
what the user provides or exports to the workspace.

## Decision order

1. **Try unauthenticated first** — `curl`, public API, `WebFetch`, search.
2. **Login wall** — form gate, 401/403, empty members shell → this skill.
3. **Never** ask for passwords in chat, skills, rules, or git.

## Login workflow

1. Open canonical login URL: `xdg-open "https://SITE/login/"`.
2. Ask the user once to log in with Bitwarden; wait for **"logged in"** (or
   screenshot / pasted menu). Record post-login URL if SSO redirects hosts.
3. Collect gated content: paste / export / describe / save HTML / screenshot.
   Methods + checklist: [reference.md](reference.md).

### Evidence boundaries

Login confirms only a browser session, not API/CLI credentials or deployment.
A working editor preview proves that preview renders; it does not prove the
published hostname serves the reviewed release. Verify the public build's exact
provenance separately, without transferring browser cookies to shell tools.
For publication and backend cutovers, separately verify the actual deployment and its approved procedure.

### Local Mailpit authentication

When a local Supabase/review environment captures sign-in mail in Mailpit:

- inspect recipient/subject metadata first; never print or retain the message
  body, OTP, magic link, cookie, or token;
- give the user browser access through a temporary **localhost-only** tunnel when
  Mailpit is guest-internal; validate it, then close it immediately after use;
- Mailpit is authentication transport only. Never cite Mailpit, Studio, direct
  SQL, or mailbox contents as product/acceptance evidence.

Check the configured base URL before a mailbox health probe: direct Mailpit
`/api/v1/info` and a proxy-prefixed route are not interchangeable. Diagnose a
wrong route separately; do not infer a failed product release from its 404.

Exact LXC tunnel and closeout pattern: [reference.md](reference.md#local-mailpit-sign-in-links).

Do **not** proceed as authenticated until the user confirms. Cookies stay in his
browser — agent shell re-fetch of gated URLs usually fails.

## When not to use

Public API → `curl`; GitHub → `gh`; docs → MCP/`WebFetch`; already-exported
files → read workspace. Headless automation with stored secrets only if the user
explicitly sets up a **local, gitignored** secret.

## When blocked

Use the host-supported decision interface: offer browser login, a public-only
pass with documented gaps, or user-exported evidence. A choice is not proof
of identity or authority and never supplies credentials.

## Non-negotiables

- Never write passwords, API keys, session cookies, or Bitwarden exports into
  tracked files.
- Never paste OTPs or magic links into chat when a same-browser localhost
  handoff is available.
- Never commit `.env`, credential JSON, or cookie dumps.
- Do not store Bitwarden master password in the toolchain.
- Warn and redact if the user pastes secrets accidentally. For API keys/tokens
  that need managed storage, use the operator's approved masked secret-capture
  mechanism — never chat/MCQ freeform. Browser vault autofill stays human-plane.

## Pointers

- Collection methods, OSINT layout, checklist: [reference.md](reference.md)
- Keep site-specific routes, account context and output paths in a separate private overlay.
