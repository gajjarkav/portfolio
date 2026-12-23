import jwt

from fastapi import Cookie, Depends, HTTPException
from sqlalchemy.orm import Session

from .security import security_key, algorithm
from ..core.db.database import get_db
from ..core.models.user import User


def get_current_admin(
    access_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
):
    if not access_token:
        raise HTTPException(status_code=401)

    try:
        payload = jwt.decode(
            access_token,
            security_key,
            algorithms=[algorithm],
        )
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        raise HTTPException(status_code=401)
    
    user = db.get(User, user_id)

    if not user or not user.is_active or not user.is_admin:
        raise HTTPException(status_code=403)

    return user

    