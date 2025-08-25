# ---- Builder ----
FROM python:3.11-slim AS builder
ENV PYTHONDONTWRITEBYTECODE=1         PYTHONUNBUFFERED=1
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential libpq-dev && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN python -m venv /venv && /venv/bin/pip install --upgrade pip && /venv/bin/pip install -r requirements.txt

# ---- Runtime ----
FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1         PYTHONUNBUFFERED=1         PATH="/venv/bin:$PATH"
WORKDIR /app
COPY --from=builder /venv /venv
COPY . .
EXPOSE 8000
CMD ["gunicorn", "-c", "gunicorn.conf.py", "app:app"]
