from ...core.const import get_constants

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from ...core.config import get_settings


settings = get_settings()
constants = get_constants()

BASE_DIR = constants.BASE_DIR
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter(
    tags=["health"],
    prefix="",
)


@router.get('/health')
def health_check(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="health.html",
        context={
            "status": "Ok",
            "app_version": settings.APP_VERSION,
            "app_description": settings.APP_DESCRIPTION,
            "docs_url": settings.DOCS_URL,
        },
    )