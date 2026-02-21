# Incident & Task Management (FastAPI)

Quick scaffold for a corporate issue tracker built with FastAPI, async SQLAlchemy, JWT auth, and Alembic.

Run locally (sqlite):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Run with Docker Compose (Postgres):

```bash
docker compose up --build
```

Default endpoints:

- `POST /auth/register` - register user
- `POST /auth/token` - get token
- `POST /projects/` - create project
- `GET /projects/` - list projects
- `POST /tasks/` - create task
- `GET /tasks/` - list tasks (filter with `status`, `priority`, `assignee_id`)
