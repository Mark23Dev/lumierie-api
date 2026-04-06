from fastapi import FastAPI
from app.core.config import settings
from app.core.lifecycle import lifespan
from app.middleware.timer import timing_middleware
from app.api.router import api_router
from fastapi.middleware.cors import CORSMiddleware


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.version,
        debug=settings.debug,
        lifespan=lifespan,
    )

    # Middleware
    app.middleware("http")(timing_middleware)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_headers=["*"],
        allow_credentials=True,
        allow_methods=["*"]
    )

    app.include_router(api_router, prefix="/api")

    return app

app = create_app()