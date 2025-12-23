import jwt
from datetime import datetime, timedelta
from django.conf import settings

from core.settings import JWT_REFRESH_TOKEN_LIFETIME_DAYS, JWT_ACCESS_TOKEN_LIFETIME_MINUTES, JWT_ALGORITHM


def generate_access_token(user_id: str) -> str:
    payload = {
        "user_id": str(user_id),
        "type": "access",
        "exp": datetime.utcnow() + JWT_ACCESS_TOKEN_LIFETIME_MINUTES,
        "iat": datetime.utcnow(),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=JWT_ALGORITHM)


def generate_refresh_token(user_id: str) -> str:
    payload = {
        "user_id": str(user_id),
        "type": "refresh",
        "exp": datetime.utcnow() + JWT_REFRESH_TOKEN_LIFETIME_DAYS,
        "iat": datetime.utcnow(),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[JWT_ALGORITHM])
