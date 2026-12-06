# Browser-authenticated research — reference

## Login workflow (detail)

### 1. Open the login URL

```bash
xdg-open "https://SITE/login-or-entry-path/"
```

Prefer the **canonical login URL** (account page, SSO entry, not a deep link
that 404s after redirect).

If the user prefers in-IDE: ask him to open the same URL in **Cursor Browser**.

### 2. Ask the user to log in with Bitwarden

Prompt clearly, once:

> Please log in using **Bitwarden** (extension autofill). Reply **"logged in"**
> when you reach the dashboard or target area.

**Bitwarden tips (when login fails):**

- Match vault entry to **exact domain** (www vs bare, subdomain)
- Unlock Bitwarden vault first if extension is locked
- Try "Autofill on page load" or manual fill from extension icon
- SSO sites may need a separate vault entry from the parent site

### 3. Wait for confirmation

Accept: **"logged in"**, screenshot, or pasted dashboard menu.

**Note:** Login may redirect to a **different host** (e.g. SSO →
`portal.example.org`). Record the **post-login URL** and platform name in
the OSINT note — it is often the real research surface, not the marketing-site
login page.

Do **not** proceed as if authenticated until the user confirms.

### 4. Collect gated content (pick one or combine)

| Method | When | Agent action |
|--------|------|----------------|
| **Paste** | Single pages, short lists | the user pastes URL + text; agent extracts and cites |
| **Export** | PDFs, newsletters, reports | the user saves to `evidence/<topic>-web/` in workspace |
| **Describe** | Navigation discovery | the user lists menu paths; agent builds hit list |
| **Save HTML** | "Save Page As" complete | Agent parses file from workspace |
| **Screenshot** | Layout-only or copy blocked | the user drops image in workspace; agent reads if supported |

**Session boundary:** Cookies stay in the user's browser. Re-fetching gated URLs
from the agent shell **without** the user's export will usually fail.

## Research pass checklist

```
Browser research — [SITE] — [DATE]
- [ ] Login URL opened
- [ ] the user confirmed logged in (Bitwarden)
- [ ] Target pages identified
- [ ] Content collected (paste / export / describe)
- [ ] Sources cited (URL + access date + PUBLIC/FACT label)
- [ ] Gaps documented
- [ ] No credentials committed to repo
```

## Output conventions

Default evidence layout (adapt per project):

| Type | Path pattern |
|------|----------------|
| Raw exports | `evidence/<topic>-web/` |
| Structured OSINT note | `evidence/<topic>-WEB-OSINT-YYYY-MM-DD.md` |
| Analysis fold-in | Project-specific profiles / timeline / README |

**Each OSINT note should include:**

- Method (public API vs browser + user export)
- Login status and collection method
- Extract table: date, URL, quote/summary, label
- Gaps and follow-up
- Changelog row

**Labelling:**

- **PUBLIC** — open web with URL + access date
- **RESTRICTED** — authorised user-provided gated copy, with URL + date and its
  access/sharing limits; receiving an export does not permit public redistribution
- **FACT** — primary-document provenance per project rules, not a sharing licence

## When not to use browser login

| Situation | Use instead |
|-----------|-------------|
| Public REST/GraphQL | `curl` / script |
| GitHub issues/PRs | `gh` CLI |
| Documentation | MCP / `WebFetch` |
| the user already exported files | Read workspace only |
| Headless automation with stored secrets | Only if the user explicitly sets up a **local, gitignored** secret — not default |

## Local Mailpit sign-in links

Use this only for a local/review environment whose email is intentionally
captured by Mailpit. It supports authentication; it does **not** prove product
behaviour, email delivery, account state, or acceptance.

### Dependencies and preflight

Required on the user's machine: `ssh`, `socat`, `curl`, and `ss`. Required on the
Proxmox host: `pct`. Required inside the target guest: `nc` or `socat`. The
operator must also know the guest ID and Mailpit HTTP port (Supabase local
commonly uses `54324`; verify live instead of assuming).

Before opening a listener:

```bash
command -v ssh socat curl ss
ssh PROXMOX_ALIAS 'command -v pct'
ssh PROXMOX_ALIAS 'pct exec VMID -- sh -c "command -v nc || command -v socat"'
```

If any dependency is absent, stop and report it. Do not install packages,
weaken the guest firewall, publish Mailpit, or substitute a `0.0.0.0`/LAN bind
without the user's separate instruction.

1. Query Mailpit **inside the guest** and print only the newest message's
   recipient, subject, creation time, and opaque message ID. Do not emit the
   body, OTP, magic link, headers, or token.
2. Prefer an already-supported private UI route. Never expose Mailpit through
   public nginx, a Cloudflare tunnel, `0.0.0.0`, or a LAN-wide bind just to
   complete review login.
3. If the mailbox is guest-internal, bridge it to the user's machine with a
   temporary `127.0.0.1` listener. For a Proxmox LXC where direct forwarding is
   blocked by the guest firewall, stream through `pct exec`:

   ```bash
   socat TCP-LISTEN:${LOCAL_PORT},bind=127.0.0.1,reuseaddr,fork \
     EXEC:'ssh PROXMOX_ALIAS pct exec VMID -- nc 127.0.0.1 MAILPIT_PORT'
   ```

   Use task-specific literal values in the executed command; do not reuse
   `$HOME`, accept untrusted variables, or bind beyond localhost.
4. Startup gate: request `http://127.0.0.1:${LOCAL_PORT}/` once and require HTTP
   200. If it fails, terminate the listener before trying another route.
5. the user opens that localhost URL in the **same browser** as the pending login
   and follows the newest intended sign-in message. The agent never copies the
   credential into chat or a repository.
6. After the user confirms login, stop the listener and verify nothing is listening
   on `${LOCAL_PORT}`. Do not leave a tunnel running between turns.

Evidence must begin after authentication at the actual product boundary. Record
only the authorised page/API result and a token-free note that local review
authentication completed; never attach Mailpit screenshots or message content.

## Site-specific workflows

Extend this procedure with separately maintained site routes, labels and output
paths. Keep private membership, account and research targets out of this package.
