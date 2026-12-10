import os
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Annotated

import jwt
from bcrypt import checkpw, gensalt, hashpw
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from src.database import get_db
from src.models import User

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

JWT_ALGORITHM = "HS256"
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY or len(SECRET_KEY) < 32:
    raise RuntimeError("SECRET_KEY is missing or shorter than 32 characters.")

ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "480"))

security = HTTPBearer()


def hash_password(plain_password: str) -> str:
    encoded = plain_password.encode(encoding="utf-8")
    hashed = hashpw(password=encoded, salt=gensalt())
    decoded = hashed.decode(encoding="utf-8")

    return decoded


def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_encoded = plain_password.encode(encoding="utf-8")
    hashed_encoded = hashed_password.encode(encoding="utf-8")

    return checkpw(password=plain_encoded, hashed_password=hashed_encoded)


def create_access_token(username: str) -> str:
    expire = datetime.now(tz=UTC) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    data = {"sub": username, "exp": expire}

    return jwt.encode(payload=data, key=SECRET_KEY, algorithm=JWT_ALGORITHM)


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(dependency=security)],
    db: Annotated[Session, Depends(dependency=get_db)],
) -> User:
    try:
        payload = jwt.decode(
            jwt=credentials.credentials, key=SECRET_KEY, algorithms=[JWT_ALGORITHM]
        )
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid or expired token.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid or expired token.")

    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired token.")

    return user
