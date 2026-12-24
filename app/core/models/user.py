from datetime import datetime

from sqlalchemy import Boolean, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from ..db.database import Base


class User(Base):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index= True)
    phone: Mapped[int] = mapped_column(unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

class AboutMe(Base):

    __tablename__ = "aboutme"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    short_bio: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255))
    alter_email: Mapped[str] = mapped_column(String(255))
    phone: Mapped[str] = mapped_column(String(255))
    alter_phone: Mapped[str] = mapped_column(String(255))
    location: Mapped[str] = mapped_column(String(255))
    img_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    resume_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    whatsapp: Mapped[str] = mapped_column(String(20))
    instagram: Mapped[str] = mapped_column(String(255))
    linkedin: Mapped[str] = mapped_column(String(255))
    github: Mapped[str] = mapped_column(String(255))
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)