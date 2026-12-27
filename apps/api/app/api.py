"""
FastAPI application.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from aegis.plugins import plugin_manager
from apps.api.app.bootstrap import bootstrap

from apps.api.app.routes.chat import (
    router as chat_router,
)

from apps.api.app.routes.health import (
    router as health_router,
)

from apps.api.app.routes.models import (
    router as models_router,
)

from apps.api.app.routes.stream import (
    router as stream_router,
)

from apps.api.app.routes.session_chat import (
    router as session_chat_router,
)

# NEW



@asynccontextmanager
async def lifespan(app: FastAPI):
    bootstrap()
    yield
    plugin_manager.shutdown()


app = FastAPI(
    title="Aegis Platform",
    version="0.1.0",
    lifespan=lifespan,
)

# ----------------------------
# CORS
# ----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:1420",
        "http://127.0.0.1:1420",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Routers
# ----------------------------

app.include_router(health_router)

app.include_router(chat_router)

app.include_router(models_router)

app.include_router(stream_router)

app.include_router(session_chat_router)

# NEW



@app.get("/")
def root():
    return {
        "name": "Aegis Platform",
        "status": "running",
        "version": "0.1.0",
    }