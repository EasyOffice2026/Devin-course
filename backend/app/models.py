from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, UniqueConstraint
from .database import Base


def utcnow():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(140), nullable=False)
    email = Column(String(180), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="student")  # admin | student
    preferred_lang = Column(String(5), nullable=False, default="en")
    created_at = Column(DateTime(timezone=True), default=utcnow)


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(140), nullable=False)
    email = Column(String(180), index=True, nullable=False)
    phone = Column(String(50), nullable=True)
    country = Column(String(80), nullable=True)
    preferred_lang = Column(String(10), nullable=False, default="en")
    experience_level = Column(String(40), nullable=False, default="complete_beginner")
    goal = Column(Text, nullable=True)
    cohort_name = Column(String(120), nullable=False, default="Cohort 1 — Live Online")
    status = Column(String(30), nullable=False, default="new")  # new | contacted | confirmed | paid | archived
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)


class StudentProgress(Base):
    __tablename__ = "student_progress"
    __table_args__ = (UniqueConstraint("user_id", "session_id", name="uq_user_session"),)

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    session_id = Column(String(40), nullable=False)
    completed = Column(Boolean, nullable=False, default=True)
    completed_at = Column(DateTime(timezone=True), default=utcnow)


class CohortSettings(Base):
    __tablename__ = "cohort_settings"

    id = Column(Integer, primary_key=True, index=True)
    brand_en = Column(String(160), nullable=False, default="Nexera AI Academy")
    brand_ar = Column(String(160), nullable=False, default="أكاديمية نيكسيرا للذكاء الاصطناعي")
    cohort_title_en = Column(String(160), nullable=False, default="Cohort 1 — Live Online")
    cohort_title_ar = Column(String(160), nullable=False, default="الدفعة الأولى — بث مباشر أونلاين")
    start_date = Column(String(80), nullable=False, default="January 12, 2027")
    start_date_ar = Column(String(80), nullable=False, default="12 يناير 2027")
    schedule_en = Column(String(180), nullable=False, default="Mon & Thu · 7:00 PM – 8:30 PM (GMT+3)")
    schedule_ar = Column(String(180), nullable=False, default="الإثنين والخميس · 7:00 – 8:30 مساءً (بتوقيت الخليج)")
    price_label = Column(String(80), nullable=False, default="$299 / Early Bird")
    price_label_ar = Column(String(80), nullable=False, default="299$ / التسجيل المبكر")
    seats_total = Column(Integer, nullable=False, default=25)
    meeting_url = Column(String(255), nullable=False, default="https://meet.google.com/nexera-devin-live")
    whatsapp_contact = Column(String(60), nullable=False, default="+965 0000 0000")
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)
