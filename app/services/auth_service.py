import bcrypt

from app.database.connection import SessionLocal
from app.database.models import User


def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    return hashed.decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


def authenticate_user(username: str, password: str):
    db = SessionLocal()

    try:
        user = (
            db.query(User)
            .filter(
                User.username == username,
                User.is_active == True
            )
            .first()
        )

        if user is None:
            return None

        if verify_password(password, user.password_hash):
            return user

        return None

    finally:
        db.close()