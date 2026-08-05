# ExpenseGuard — Project Roadmap

**ExpenseGuard**: an internal expense management platform. Employees submit
expenses with receipts, managers approve/reject, finance admins reimburse and
export reports. This is the shape of a real internal fintech tool — the same
category of app that generates real AppSec findings at companies like Affirm.

This roadmap is the spine of your interview prep. Each milestone raises the
bar on code quality *and* on what you're expected to reason about unprompted.

---

## Milestone 1 — Junior level (this drop)
**Goal: a working, deployable app that looks like a normal early-stage internal tool.**

- Flask backend, blueprint-per-domain (`auth`, `expenses`, `users`, `admin`)
- SQLAlchemy models: `User`, `Expense`, `Receipt`, `Comment`, `AuditLog`
- JWT-based auth (access token only, no refresh yet — that's a Milestone 2 conversation)
- Role model: `employee`, `manager`, `finance_admin`
- Expense submission with file (receipt) upload
- Manager approval workflow
- Basic React-free frontend (server-rendered + fetch) so you can inspect
  requests easily in Burp without fighting a SPA build
- Postgres via Docker Compose
- One GitHub Actions workflow: lint + test on PR
- README with local run instructions

**What you should be able to explain after Milestone 1:**
- Why JWT vs session cookies for this app, and what you gave up either way
- How the role model is enforced (and where you *assumed* it's enforced vs verified it)
- What your trust boundaries are (browser ↔ API, API ↔ DB, API ↔ filesystem)

## Milestone 2 — Intermediate
- Refresh tokens + revocation list
- Password reset flow
- CORS policy for a hypothetical separate frontend origin
- Manager→employee org hierarchy (adds real authorization complexity)
- File upload hardening pass (you'll do this *after* testing the naive version)
- Dependency pinning + Dependabot config
- Second GitHub Actions workflow: CodeQL + secret scanning
- Structured audit logging

## Milestone 3 — Production quality
- Rate limiting, account lockout policy
- Admin export endpoint (CSV/PDF) — classic place for SSRF/IDOR-adjacent bugs
- Internal "webhook" integration point (simulates a real fintech's third-party
  integrations — payment processor callback, HRIS sync, etc.)
- Pre-commit hooks, branch protection rules, CODEOWNERS
- Threat model doc using STRIDE, formally reviewed by "you" as Staff reviewer
- Full architecture + data flow diagrams

## Milestone 4 — Staff Engineer review
- You perform a full secure code review of the entire codebase as if onboarding
  as the AppSec engineer for this team, and produce a findings report
  (CWE/OWASP mapped, CVSS-scored, remediation-prioritized) — **written by you,
  reviewed by me acting as your Staff reviewer, pushing back on anything shallow**
- You fix issues via real PRs against this repo (branch, PR, review comments,
  merge) — this is your GitHub live-coding rehearsal
- Final mock interview loop: Background Dive → AppSec interview → live coding
  → Hiring Manager, back to back, no breaks, exactly like your real day

---

## How we'll work

1. I ship code in chunks tied to the current milestone.
2. Before I explain *anything*, I ask you to review it first and tell me what
   you'd flag as a reviewer. I will push back if it's shallow.
3. I will not tell you where issues are. You find them via code review and via
   Burp against the running app. I'll confirm or redirect your reasoning, not
   hand you answers.
4. Every design choice gets interrogated from security/scalability/performance/
   product/DX/business-risk/customer-trust angles before we move on.

We're on Milestone 1 now. Get it running locally first — instructions below —
then start your first secure code review pass before you touch Burp.
