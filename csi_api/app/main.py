import logging
from fastapi import FastAPI
from .core.logging_config import configure_logging
from .routers import analyze, rules, health, categories

configure_logging()
logger = logging.getLogger(__name__)

def create_app() -> FastAPI:
    app = FastAPI(
        title="CSI Compliance API",
        version="1.4.0",
        description="API d'analyse de conformité Livre VI du CSI avec apprentissage (règles + catégories) et export PDF.",
    )
    app.include_router(health.router)
    app.include_router(analyze.router)
    app.include_router(rules.router)
    app.include_router(categories.router)
    return app

app = create_app()
