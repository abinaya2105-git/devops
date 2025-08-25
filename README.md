# To-Do Web App (Flask) — Dockerized & Render-ready

Beginner-friendly DevOps project: a tiny Flask + SQLAlchemy To‑Do app that you can run locally, dockerize, push to GitHub, and deploy on Render.

## 1) Prerequisites
- Python 3.11+
- Git + Git Bash (Windows)
- Docker Desktop
- GitHub account
- Render account

## 2) Run locally (no Docker)
```bash
# from the project root
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash
# or: source .venv/bin/activate # macOS/Linux

pip install -r requirements.txt
python app.py
# visit http://127.0.0.1:5000
```

## 3) Run locally with Docker
```bash
docker build -t todo-flask .
docker run --rm -p 8000:8000 --name todo-app todo-flask
# visit http://localhost:8000
```

## 4) Create GitHub repo & push
```bash
git init
git add .
git commit -m "Initial commit: Flask To-Do app"
# Create an empty repo on GitHub (no README). Then:
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## 5) Deploy to Render (Docker)
1. On Render: **New** → **Web Service** → connect your GitHub repo.
2. Select **Docker**. Render auto-detects the `Dockerfile`.
3. Confirm **Port** is `8000` (from `gunicorn.conf.py`).
4. Click **Create Web Service**; wait for build & deploy to finish.

### Optional: persistent DB with Render PostgreSQL
1. On Render: **New** → **PostgreSQL** → Create.
2. After provisioning, open the DB and copy the **Internal Database URL**.
3. Go to your Web Service → **Environment** → add variable `DATABASE_URL=<that URL>`.
4. Redeploy. Your data will now persist.

## 6) Useful endpoints
- `/` — Web UI
- `/api/todos` (GET)
- `/api/todos` (POST JSON: `{ "title": "Task" }`)
- `/api/todos/<id>` (PATCH toggle)
- `/api/todos/<id>` (DELETE)
- `/healthz`

## 7) Notes
- Local uses SQLite file `todo.db` (ignored by Git).
- On Render, if `DATABASE_URL` is not set, SQLite runs in the container and resets on redeploy.
- `gunicorn` serves the app in Docker at port 8000.
