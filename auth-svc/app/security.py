import os, jwt, uuid
from datetime import datetime, timedelta, timezone

import bcrypt
from pydantic import EmailStr
from passlib.context import CryptContext

JWT_SECRET = os.getenv("JWT_SECRET", "devsecret")
EXPIRES_MIN = int(os.getenv("JWT_EXPIRES_MIN", "60"))

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def mint_token(sub: str, email: EmailStr | None = None, roles: str = "USER") -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": sub,
        "email": str(email) if email else None,
        "roles": roles,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=EXPIRES_MIN)).timestamp()),
        "iss": "auth-svc"
    }
    return jwt.encode(payload, JWT_SECRET, algorithm="HS256")


def deterministic_user_id(email: EmailStr) -> str:
    # Deterministic UUID for learning/demo. Later, real DB IDs.
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"user:{email}"))


def hash_pw(pw: str) -> str:
    return pwd_context.hash(pw)


def verify_pw(pw: str, hashed: str) -> bool:
    return pwd_context.verify(pw, hashed)
