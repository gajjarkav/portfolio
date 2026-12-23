from ...core.const import get_constants

from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from ...core.db.database import get_db
from ...core.models.user import AboutMe


constants = get_constants()

BASE_DIR = constants.BASE_DIR
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter(
    prefix="",
    tags=["about"],
)

@router.get('/about')
def get_about_page(request: Request, db: Session = Depends(get_db)):
    about = db.get(AboutMe, 1)

    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={
            "about": about
        },
    )
