from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates


BASE_DIR = Path(__file__).resolve().parents[2]
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter(
    tags=["health"],
    prefix="",
)


@router.get("/health")
def health_check(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="health.html",
        context={
            "status": "Ok"
        },
    )