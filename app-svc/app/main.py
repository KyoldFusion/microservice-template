from fastapi import FastAPI, Depends, HTTPException
from .routers import app as app_router


def create_app():
    app = FastAPI(title="app-svc")
    app.include_router(app_router.router, tags=["applications"])

    @app.get("/app/health")
    def health():
        return {"status": "ok"}
    return app


app = create_app()
