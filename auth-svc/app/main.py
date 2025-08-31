from fastapi import FastAPI, Depends, HTTPException
from .routers import auth

app = FastAPI(title="auth-svc")
app.include_router(auth.router, tags=["auth"])


def create_app():
    @app.get("/auth/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()
