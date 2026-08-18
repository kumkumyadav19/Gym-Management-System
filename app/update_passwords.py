from app.database.connection import SessionLocal
from app.database.models import User
from app.services.auth_service import hash_password


def update_passwords():
    db = SessionLocal()

    try:
        admin = (
            db.query(User)
            .filter(User.username == "admin")
            .first()
        )

        reception = (
            db.query(User)
            .filter(User.username == "reception")
            .first()
        )

        if admin:
            admin.password_hash = hash_password("admin123")

        if reception:
            reception.password_hash = hash_password("reception123")

        db.commit()

        print("Passwords updated successfully!")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        db.close()


if __name__ == "__main__":
    update_passwords()