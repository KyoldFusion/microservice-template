FROM python:3.11-slim
WORKDIR /app

COPY ./auth-svc/pyproject.toml /app/
RUN pip install --no-cache-dir \
    fastapi \
    "uvicorn[standard]" \
    PyJWT \
    "pydantic[email]" \
    "passlib[bcrypt]" \
    SQLAlchemy \
    "psycopg[binary]"\
    alembic

COPY ./auth-svc/app /app/app

COPY ./auth-svc/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
CMD ["/entrypoint.sh"]

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
