from fastapi import APIRouter

from .routers.health import router as health_router
from .routers.index import router as index_router


api_router = APIRouter()


api_router.include_router(health_router)
api_router.include_router(index_router)