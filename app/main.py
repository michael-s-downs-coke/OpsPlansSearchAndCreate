from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from .routes import router as api_router
# from utils.fake_reindexer import start_fake_reindexer, stop_fake_reindexer  # Optional: fake re-index job

load_dotenv()

def create_app() -> FastAPI:
    app = FastAPI(
        title=os.getenv("APP_NAME", "FastAPIDockerServiceAzureTEMPLATE"),
        version="0.1.0",
        description="Starter FastAPI microservice template."
    )

    # ---- CORS (customize or remove) ----
    cors_origins = os.getenv("CORS_ALLOW_ORIGINS", "*")
    allowed = [o.strip() for o in cors_origins.split(",")] if cors_origins else ["*"]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ---- Routers ----
    app.include_router(api_router, prefix="/api")

    # ---- Lifecycle hooks (optional) ----
    # @app.on_event("startup")
    # async def _startup():
    #     # Start a fake timer-driven re-indexer (demonstration only)
    #     start_fake_reindexer()

    # @app.on_event("shutdown")
    # async def _shutdown():
    #     # Stop the fake re-indexer cleanly
    #     stop_fake_reindexer()

    return app

app = create_app()
