from datetime import date

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
)

from sqlalchemy.orm import relationship

from .connection import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="Receptionist")
    is_active = Column(Boolean, default=True, nullable=False)


class Member(Base):
    __tablename__ = "members"

    member_id = Column(Integer, primary_key=True, autoincrement=True)

    name = Column(String(100), nullable=False)
    phone = Column(String(15), unique=True, nullable=False)

    gender = Column(String(20))

    emergency_contact_name = Column(String(100))
    emergency_contact_phone = Column(String(15))

    join_date = Column(Date, nullable=False, default=date.today)

    status = Column(
        String(20),
        nullable=False,
        default="Active"
    )

    memberships = relationship(
        "Membership",
        back_populates="member"
    )

class MembershipPlan(Base):
    __tablename__ = "membership_plans"

    plan_id = Column(Integer, primary_key=True, autoincrement=True)

    plan_name = Column(String(50), unique=True, nullable=False)

    duration_months = Column(
        Integer,
        nullable=False
    )

    price = Column(
        Numeric(10, 2),
        nullable=False
    )

    description = Column(Text)

    memberships = relationship(
        "Membership",
        back_populates="plan"
    )

class Membership(Base):
    __tablename__ = "memberships"

    membership_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    member_id = Column(
        Integer,
        ForeignKey("members.member_id"),
        nullable=False
    )

    plan_id = Column(
        Integer,
        ForeignKey("membership_plans.plan_id"),
        nullable=False
    )

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    status = Column(
        String(20),
        nullable=False,
        default="Active"
    )

    member = relationship(
        "Member",
        back_populates="memberships"
    )

    plan = relationship(
        "MembershipPlan",
        back_populates="memberships"
    )

    payments = relationship(
        "Payment",
        back_populates="membership"
    )

class Payment(Base):
    __tablename__ = "payments"

    payment_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    membership_id = Column(
        Integer,
        ForeignKey("memberships.membership_id"),
        nullable=False
    )

    amount = Column(
        Numeric(10, 2),
        nullable=False
    )

    payment_date = Column(
        Date,
        nullable=False,
        default=date.today
    )

    payment_method = Column(
        String(30),
        nullable=False
    )

    payment_status = Column(
        String(20),
        nullable=False,
        default="Completed"
    )

    membership = relationship(
        "Membership",
        back_populates="payments"
    )