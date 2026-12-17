from sqlalchemy.orm import Session
from .config import settings
from .models import User, CohortSettings, Enrollment, StudentProgress
from .auth import hash_password


def seed_database(db: Session):
    # Seed Admin account
    admin = db.query(User).filter(User.email == settings.admin_email).first()
    if not admin:
        admin = User(
            full_name="Course Instructor (Admin)",
            email=settings.admin_email,
            password_hash=hash_password(settings.admin_password),
            role="admin",
            preferred_lang="en",
        )
        db.add(admin)

    # Seed Demo Student account
    student = db.query(User).filter(User.email == settings.demo_student_email).first()
    if not student:
        student = User(
            full_name="Demo Student / متدرب تجريبي",
            email=settings.demo_student_email,
            password_hash=hash_password(settings.demo_student_password),
            role="student",
            preferred_lang="en",
        )
        db.add(student)
        db.flush()
        # Mark first 2 sessions complete for demo student so progress bar is visible
        for sid in ("s1", "s2"):
            db.add(StudentProgress(user_id=student.id, session_id=sid, completed=True))

    # Seed default Cohort Settings
    cohort = db.query(CohortSettings).first()
    if not cohort:
        db.add(CohortSettings())

    # Seed 3 sample enrollments so Admin Portal looks realistic out of the box
    if db.query(Enrollment).count() == 0:
        samples = [
            Enrollment(
                full_name="Omar Al-Mutairi",
                email="omar.m@example.com",
                phone="+965 5512 3490",
                country="Kuwait",
                preferred_lang="ar",
                experience_level="complete_beginner",
                goal="Build a custom inventory & delivery tracker for my retail shop.",
                status="confirmed",
                notes="Joined early bird list",
            ),
            Enrollment(
                full_name="Sarah Al-Qahtani",
                email="sarah.q@example.com",
                phone="+966 5044 8821",
                country="Saudi Arabia",
                preferred_lang="en",
                experience_level="some_nocode",
                goal="Launch an internal CRM and invoice portal for our consultancy.",
                status="paid",
                notes="Seat reserved for Cohort 1",
            ),
            Enrollment(
                full_name="Tariq Mansour",
                email="tariq.mansour@example.com",
                phone="+971 5299 1140",
                country="UAE",
                preferred_lang="ar",
                experience_level="complete_beginner",
                goal="Learn how to direct Devin to build SaaS prototypes without hiring a dev team.",
                status="new",
            ),
        ]
        db.add_all(samples)

    db.commit()
