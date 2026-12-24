from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from pathlib import Path

from .api.router import api_router
from .core.config import get_settings


BASE_DIR = Path(__file__).resolve().parent

(BASE_DIR / "static" / "uploads").mkdir(parents=True, exist_ok=True)

settings = get_settings()

def create_app() -> FastAPI:
    app = FastAPI(
        version=settings.APP_VERSION,
        description=settings.APP_DESCRIPTION,
        docs_url=settings.DOCS_URL
    )

    app.include_router(api_router)

    app.mount(
        "/static",
        StaticFiles(directory=str(BASE_DIR / "static")),
        name="static",
    )

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(

    )