from datetime import date

from app.database.connection import SessionLocal
from app.database.models import Member
from app.database.models import (
    Member,
    Membership,
    MembershipPlan,
)

def add_member(
    name,
    phone,
    gender=None,
    emergency_contact_name=None,
    emergency_contact_phone=None,
):
    db = SessionLocal()

    try:
        existing_member = (
            db.query(Member)
            .filter(Member.phone == phone)
            .first()
        )

        if existing_member:
            return None, "A member with this phone number already exists."

        member = Member(
            name=name,
            phone=phone,
            gender=gender,
            emergency_contact_name=emergency_contact_name,
            emergency_contact_phone=emergency_contact_phone,
            join_date=date.today(),
            status="Active",
        )

        db.add(member)
        db.commit()
        db.refresh(member)

        return member, "Member added successfully."

    except Exception as e:
        db.rollback()
        return None, str(e)

    finally:
        db.close()


def get_members(search_text=""):
    db = SessionLocal()

    try:
        query = db.query(Member)

        if search_text:
            query = query.filter(
                (Member.name.ilike(f"%{search_text}%"))
                | (Member.phone.ilike(f"%{search_text}%"))
            )

        return query.order_by(Member.member_id.desc()).all()

    finally:
        db.close()

def get_all_memberships():
    db = SessionLocal()

    try:
        return (
            db.query(Membership)
            .join(Member)
            .join(MembershipPlan)
            .order_by(Membership.membership_id.desc())
            .all()
        )

    finally:
        db.close()