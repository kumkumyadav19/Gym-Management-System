from datetime import date
from dateutil.relativedelta import relativedelta
from sqlalchemy.orm import joinedload

from app.database.connection import SessionLocal
from app.database.models import (
    Member,
    Membership,
    MembershipPlan,
)

def get_member_memberships(member_id):
    db = SessionLocal()

    try:
        return (
            db.query(Membership)
            .options(
                joinedload(Membership.plan)
            )
            .filter(
                Membership.member_id == member_id
            )
            .order_by(
                Membership.start_date.desc()
            )
            .all()
        )

    finally:
        db.close()

def get_members():
    db = SessionLocal()

    try:
        return (
            db.query(Member)
            .filter(Member.status == "Active")
            .order_by(Member.name)
            .all()
        )
    finally:
        db.close()


def get_membership_plans():
    db = SessionLocal()

    try:
        return (
            db.query(MembershipPlan)
            .order_by(MembershipPlan.duration_months)
            .all()
        )
    finally:
        db.close()

def create_membership(member_id, plan_id, start_date):
    db = SessionLocal()

    try:
        member = (
            db.query(Member)
            .filter(Member.member_id == member_id)
            .first()
        )

        plan = (
            db.query(MembershipPlan)
            .filter(MembershipPlan.plan_id == plan_id)
            .first()
        )

        if not member:
            return None, "Member not found."

        if not plan:
            return None, "Membership plan not found."

        # Check for an existing active membership
        existing = (
            db.query(Membership)
            .filter(
                Membership.member_id == member_id,
                Membership.status == "Active"
            )
            .first()
        )

        if existing:
            return None, "This member already has an active membership."

        end_date = (
            start_date +
            relativedelta(months=plan.duration_months)
        )

        membership = Membership(
            member_id=member_id,
            plan_id=plan_id,
            start_date=start_date,
            end_date=end_date,
            status="Active",
        )

        db.add(membership)
        db.commit()
        db.refresh(membership)

        return membership, "Membership created successfully."

    except Exception as e:
        db.rollback()
        return None, str(e)

    finally:
        db.close()

def get_all_memberships():
    db = SessionLocal()

    try:
        return (
            db.query(Membership).options(
                joinedload(Membership.member),
                joinedload(Membership.plan)
            )
            .order_by(Membership.membership_id.desc())
            .all()
        )

    finally:
        db.close()