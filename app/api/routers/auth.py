from datetime import datetime

from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

from ...core.db.database import get_db
from ...core.models.user import AboutMe, User
from ...core.security import create_access_token, verify_password
from ...core.const import get_constants
from ...core.dependencies import get_current_admin


router = APIRouter(prefix='/auth', tags=["auth"])
constants = get_constants()
BASE_DIR = constants.BASE_DIR

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@router.post('/login')
def login(
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.scalar(select(User).where(User.email == email))

    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="invalid email or password"
        )

    token = create_access_token(user.id)

    response = RedirectResponse(
        url='/auth/admin',
        status_code=303
    )
    
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        max_age=8 * 60 * 60,
        secure=False,
        samesite="lax",
    )

    return response

@router.get('/login')
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )
    
@router.get('/admin')
def admin_page(
    request: Request,
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    about = db.get(AboutMe, 1)

    return templates.TemplateResponse(
        request=request,
        name="admin.html",
        context={
            "admin": admin,
            "about": about,
        },
    )


@router.post('/admin/about')
def update_about(
    title: str = Form(...),
    short_bio: str = Form(...),
    description: str = Form(...),
    email: str = Form(...),
    alter_email: str = Form(""),
    phone: str = Form(...),
    alter_phone: str = Form(""),
    location: str = Form(...),
    admin=Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    about = db.get(AboutMe, 1)
    if about is None:
        about = AboutMe(id=1)
        db.add(about)

    about.title = title.strip()
    about.short_bio = short_bio.strip()
    about.description = description.strip()
    about.email = email.strip()
    about.alter_email = alter_email.strip()
    about.phone = phone.strip()
    about.alter_phone = alter_phone.strip()
    about.location = location.strip()
    about.updated_at = datetime.utcnow()

    db.commit()

    return RedirectResponse(url="/auth/admin", status_code=303)
