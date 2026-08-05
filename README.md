# ExpenseGuard

An internal expense management platform: employees submit expenses with
receipts, managers approve or reject them, and finance admins export reports
and sync the employee roster from HR systems.

This repo is built as an **AppSec training and interview-prep project** —
see `docs/ROADMAP.md` for how it's meant to be used. It is intentionally
built to look and behave like a normal internal engineering team's codebase,
not a deliberately-broken training lab. Treat it accordingly: read the code,
run it, test it, don't assume anything is "safe by design" just because it's
a demo.

## Architecture

- **Frontend**: static HTML/JS served by nginx (`frontend/`), talks to the
  API over `fetch`.
- **Backend**: Flask app (`backend/`), blueprint per domain: `auth`,
  `expenses`, `users`, `admin`.
- **Database**: Postgres.
- **Auth**: JWT bearer tokens (`Authorization: Bearer <token>`), issued on
  login/register.
- **Roles**: `employee`, `manager`, `finance_admin`.

See `docs/ARCHITECTURE.md` and `docs/THREAT_MODEL.md` for more detail.

## Requirements to run locally

You need:

- **Docker** and **Docker Compose** (Docker Desktop on Mac/Windows, or
  `docker` + `docker-compose-plugin` on Linux) — this is the only hard
  requirement to get the full stack running.

Optional, for working on the code directly / testing:

- **Python 3.12** and `pip` (if you want to run the backend outside Docker,
  or run the test suite locally)
- **Burp Suite** (Community edition is fine) — for intercepting and
  modifying requests against the running app
- **git** and a **GitHub account** — to fork/clone, branch, and open PRs
  against your own copy of this repo

## Running it

```bash
# from the project root
docker compose up --build
```

This starts three containers:

| Service  | URL                     |
|----------|-------------------------|
| frontend | http://localhost:8080   |
| backend  | http://localhost:5000   |
| db       | localhost:5432 (postgres) |

Seed accounts (created automatically on first boot):

| Role          | Email                         | Password      |
|---------------|--------------------------------|---------------|
| employee      | employee@expenseguard.io      | ChangeMe123!  |
| manager       | manager@expenseguard.io       | ChangeMe123!  |
| finance_admin | finance.admin@expenseguard.io | ChangeMe123!  |

To point Burp at it: configure your browser (or Burp's embedded browser) to
proxy through Burp, hit `http://localhost:8080`, log in, and start poking at
requests to `http://localhost:5000/api/...`.

### Running the backend without Docker

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL="sqlite:///dev.db"   # quick local option, no postgres needed
export JWT_SECRET="dev-secret"
python run.py
```

### Running tests

```bash
cd backend
pip install pytest
pytest -v
```

## API surface (for reference while testing)

```
POST   /api/auth/register
POST   /api/auth/login
GET    /api/auth/me

POST   /api/expenses                     (multipart/form-data, receipt optional)
GET    /api/expenses
GET    /api/expenses/<id>
GET    /api/expenses/<id>/receipt
POST   /api/expenses/<id>/review         (manager/finance_admin)
POST   /api/expenses/<id>/comments

GET    /api/users
GET    /api/users/<id>
PATCH  /api/users/<id>

GET    /api/admin/reports/export         (finance_admin)
POST   /api/admin/integrations/hris-sync (finance_admin)
```

## What to do with this repo

1. Get it running.
2. Do a secure code review pass over `backend/app/` *before* you start
   testing with Burp — treat it like you're reviewing a teammate's PR.
   Write down what you'd flag, with reasoning, before checking anything
   dynamically.
3. Then test it with Burp as an authenticated user in each role, and again
   comparing behavior across roles.
4. Track findings the way you would in a real engagement: what it is, how
   you found it, how you'd prove impact, how you'd prioritize it, and what
   the fix looks like.
5. Move to `docs/ROADMAP.md` Milestone 2 once you've done a full pass.
