from fastapi import APIRouter

from .routers.health import router as health_router
from .routers.index import router as index_router
from .routers.about import router as about_router
from .routers.projects import router as project_router
from .routers.auth import router as auth_router


api_router = APIRouter()


api_router.include_router(health_router)
api_router.include_router(index_router)
api_router.include_router(about_router)
api_router.include_router(project_router)
api_router.include_router(auth_router)