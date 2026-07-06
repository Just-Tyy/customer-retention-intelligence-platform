"""
FastAPI application entry point.
"""

from fastapi import FastAPI

from config import (
    PROJECT_NAME,
    PROJECT_DESCRIPTION,
    PROJECT_VERSION,
)

from app.api.routes import router

app = FastAPI(
    title=PROJECT_NAME,
    description=PROJECT_DESCRIPTION,
    version=PROJECT_VERSION,
    contact={
        "name": "AbdulFattah Komolafe",
        "url": "https://github.com/just-Tyy",
    },
    license_info={
        "name": "MIT",
    },
    docs_url="/docs",
    redoc_url="/redoc",
)


@app.get(
    "/",
    tags=["Root"],
    summary="API Home",
)
def root():
    """
    Root endpoint.
    """
    return {
        "service": PROJECT_NAME,
        "version": PROJECT_VERSION,
        "status": "running",
        "documentation": "/docs",
        "redoc": "/redoc",
        "health_check": "/api/v1/health",
    }


app.include_router(router)