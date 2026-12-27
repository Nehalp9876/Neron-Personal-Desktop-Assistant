"""FastAPI entry point for the Neron backend."""

from contextlib import asynccontextmanager

from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
from fastapi.middleware.cors import CORSMiddleware  # pyright: ignore[reportMissingImports]

from backend.config import settings
from backend.logger import logger
from backend.core.agent import Agent
from backend.api.routes import router as api_router
from backend.api.websocket import router as ws_router

agent = Agent()


@asynccontextmanager    
async def lifespan(app: FastAPI):
    """Startup and shutdown lifecycle."""
    logger.info("Neron backend starting...")
    await agent.start()
    yield
    await agent.stop()
    logger.info("Neron backend stopped")


app = FastAPI(
    title="Neron API",
    description="Neron - AI Desktop Assistant Backend",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)
app.include_router(ws_router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "Neron",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }

