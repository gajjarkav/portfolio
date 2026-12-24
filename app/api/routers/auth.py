from datetime import datetime
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Request, Depends, Form, HTTPException, UploadFile, File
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

UPLOAD_DIR = BASE_DIR / "static" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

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
async def update_about(
    title: str = Form(...),
    short_bio: str = Form(...),
    description: str = Form(...),
    email: str = Form(...),
    alter_email: str = Form(""),
    phone: str = Form(...),
    alter_phone: str = Form(""),
    location: str = Form(...),
    image: UploadFile | None = File(None),
    resume: UploadFile | None = File(None),
    whatsapp: str = Form(...),
    github: str = Form(...),
    instagram: str = Form(...),
    linkedin: str = Form(...),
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
    about.instagram = instagram.strip()
    about.linkedin = linkedin.strip()
    about.whatsapp = whatsapp.strip()
    about.github = github.strip()
    about.updated_at = datetime.utcnow()

    if image and image.filename:
        allowed_types = {
            "image/jpeg": ".jpeg",
            "image/jpg": ".jpg",
            "image/png": ".png",
            "image/webp": ".webp",
        }

        if image.content_type not in allowed_types:
            raise HTTPException(
                status_code=400,
                detail="only jpg, png, webp images are allowed",
            )

        extension = allowed_types[image.content_type]
        filename = f"about-{uuid4().hex}{extension}"
        file_path = UPLOAD_DIR / filename

        image_bytes = await image.read()

        if len(image_bytes) > 5 * 1024 * 1024:
            raise HTTPException(
                status_code=400,
                detail="image must be smaller than 5 MB",
            )

        file_path.write_bytes(image_bytes)

        about.img_url = f"/static/uploads/{filename}"

    if resume and resume.filename:
        allowed_types = {
                "application/pdf": ".pdf",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
        }

        if resume.content_type not in allowed_types:
                raise HTTPException(
                        status_code=400,
                        detail="only pdf or docx files are allowed",
                )
        extension = allowed_types[resume.content_type]
        filename = f"about-{uuid4().hex}{extension}"
        file_path = UPLOAD_DIR / filename

        resume_bytes = await resume.read()

        if len(resume_bytes) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=400,
                detail="file must be smaller than 10 MB"
            )

        file_path.write_bytes(resume_bytes)

        about.resume_url = f"/static/uploads/{filename}"

    db.commit()

    return RedirectResponse(url="/auth/admin", status_code=303)
