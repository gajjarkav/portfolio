from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from .config import get_settings


settings = get_settings()

password_hash = PasswordHash.recommended()

security_key = settings.SECURITY_KEY

algorithm = settings.ALGORITHM


def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)

def create_access_token(user_id: int) -> str:
    expires = datetime.now(timezone.utc) + timedelta(hours=8)

    payload = {
        "sub": str(user_id),
        "exp": expires,
    }

    return jwt.encode(payload, security_key, algorithm=algorithm)
    