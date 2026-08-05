# Architecture — Milestone 1

## Components

```
                     ┌─────────────────┐
   Browser  ───────▶ │  frontend        │
   (employee/        │  (nginx, static  │
   manager/          │  HTML+JS)        │
   finance admin)    └────────┬─────────┘
                               │ fetch() over HTTP
                               ▼
                     ┌──────────────────┐        ┌────────────────┐
                     │  backend         │──────▶ │  Postgres        │
                     │  (Flask REST API)│        │  (users,         │
                     │                  │◀──────│   expenses,       │
                     └────────┬─────────┘        │   comments,       │
                               │                   │   audit_logs)    │
                               │                   └────────────────┘
                               ▼
                     ┌──────────────────┐
                     │  local filesystem │
                     │  (receipt uploads)│
                     └──────────────────┘

                     ┌──────────────────┐
   finance_admin ───▶│  external HRIS   │  (outbound call, URL supplied
   (admin action)    │  endpoint        │   at request time by the caller)
                     └──────────────────┘
```

## Trust boundaries

1. **Browser ↔ backend** — untrusted input boundary. Everything arriving
   here (JSON bodies, form fields, file uploads, JWTs) is attacker-controlled
   until validated.
2. **Backend ↔ Postgres** — the backend is the only thing that talks to the
   DB. All query construction happens in Python/SQLAlchemy.
3. **Backend ↔ filesystem** — receipt uploads land in a shared volume the
   backend container reads and writes.
4. **Backend ↔ external HRIS** — the one place this service makes outbound
   requests to a URL that isn't hardcoded at deploy time.

## Roles

- `employee` — submit expenses, view own expenses, comment.
- `manager` — everything an employee can do, plus review (approve/reject)
  expenses submitted by their direct reports.
- `finance_admin` — everything a manager can do, plus export reports and
  trigger the HRIS sync.

## Open questions to bring to your Background Dive prep

- Where exactly is authorization enforced for each role, and is it enforced
  the same way everywhere, or does it vary route to route?
- What happens if `manager_id` is null, or points to a non-manager?
- What's the actual boundary of "your team" for a manager — direct reports
  only, or the whole reporting tree?
- Who can see whose receipts, and is that the same answer as who can see
  whose expense records?
