from fastapi import FastAPI

from .api.router import api_router
from .core.config import get_settings



settings = get_settings()

def create_app() -> FastAPI:
    app = FastAPI(
        version=settings.APP_VERSION,
        description=settings.APP_DESCRIPTION,
        docs_url=settings.DOCS_URL
    )

    app.include_router(api_router, prefix="")

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(

    )