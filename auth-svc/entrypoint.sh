#!/usr/bin/env bash
set -euo pipefail

# retry until DB is ready, then migrate
echo "Waiting for DB and running migrations..."
for i in {1..30}; do
  if alembic upgrade head >/dev/null 2>&1; then
    echo "Migrations applied."
    break
  fi
  echo "DB not ready yet, retrying ($i/30)..."
  sleep 2
done

# if still not migrated, show logs and exit
alembic upgrade head

# start the app
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
