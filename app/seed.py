from app.database.connection import SessionLocal
from app.database.models import User, MembershipPlan
from app.services.auth_service import hash_password


def seed_database():
    db = SessionLocal()

    try:
        # -------------------------
        # Users
        # -------------------------

        admin = User(
            username="admin",
            password_hash=hash_password("admin123"),
            role="Admin"
        )

        receptionist = User(
            username="reception",
            password_hash=hash_password("reception123"),
            role="Receptionist"
        )

        db.add_all([admin, receptionist])

        # -------------------------
        # Membership Plans
        # -------------------------

        plans = [
            MembershipPlan(
                plan_name="Monthly",
                duration_months=1,
                price=1500,
                description="1 month gym membership"
            ),
            MembershipPlan(
                plan_name="Quarterly",
                duration_months=3,
                price=4000,
                description="3 month gym membership"
            ),
            MembershipPlan(
                plan_name="Half Yearly",
                duration_months=6,
                price=7000,
                description="6 month gym membership"
            ),
            MembershipPlan(
                plan_name="Annual",
                duration_months=12,
                price=12000,
                description="12 month gym membership"
            ),
        ]

        db.add_all(plans)

        db.commit()

        print("Seed data inserted successfully!")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()