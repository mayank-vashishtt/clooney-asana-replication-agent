from __future__ import annotations

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .db import init_db
from .routes.home import router as home_router
from .routes.projects import router as projects_router
from .routes.tasks import router as tasks_router

logger = logging.getLogger(__name__)

def create_app() -> FastAPI:
    try:
        init_db()
    except Exception as e:
        logger.exception("Database initialization failed: %s", e)
        # continue startup so diagnostics endpoints can run; fail early if you prefer
    app = FastAPI(title="Asana-like Backend API", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(home_router)
    app.include_router(projects_router)
    app.include_router(tasks_router)

    return app

app = create_app()