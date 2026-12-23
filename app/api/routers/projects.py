from ...core.const import get_constants

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates


constants = get_constants()

BASE_DIR = constants.BASE_DIR
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter(
    prefix="",
    tags=["projects"],
)

@router.get("/projects")
def get_index_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="projects.html"
    )