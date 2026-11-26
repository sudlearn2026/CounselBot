from datetime import datetime, timedelta, timezone
import os

from jose import jwt
from dotenv import load_dotenv

from backend.app.services.user_loader import get_user

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY is missing from .env")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def authenticate_user(username: str, password: str) -> dict:
    try:
        user = get_user(username)
    except ValueError:
        raise ValueError("Invalid username or password.")

    if user["password"] != password:
        raise ValueError("Invalid username or password.")

    return user


def create_access_token(user: dict) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": user["username"],
        "exp": expires_at
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user_from_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if not username:
            raise ValueError("Invalid token.")

        return get_user(username)

    except Exception as exc:
        raise ValueError("Invalid or expired authentication token.") from exc