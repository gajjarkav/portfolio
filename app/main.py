from fastapi import FastAPI

from .api.router import api_router
from .core.config import get_settings



settings = get_settings()

def create_app() -> FastAPI:
    app = FastAPI(
        version=settings.APP_VERSION
    )

    app.include_router(api_router, prefix="/api")

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(

    )