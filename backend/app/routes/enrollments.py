import csv
import io
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Enrollment, CohortSettings, User
from ..auth import require_admin

router = APIRouter(tags=["enrollments"])


class EnrollmentCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=140)
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=50)
    country: Optional[str] = Field(None, max_length=80)
    preferred_lang: str = Field("en", pattern="^(en|ar|both)$")
    experience_level: str = Field("complete_beginner", max_length=40)
    goal: Optional[str] = Field(None, max_length=1000)


class EnrollmentUpdate(BaseModel):
    status: Optional[str] = Field(None, pattern="^(new|contacted|confirmed|paid|archived)$")
    notes: Optional[str] = Field(None, max_length=1000)


class CohortSettingsUpdate(BaseModel):
    brand_en: Optional[str] = None
    brand_ar: Optional[str] = None
    cohort_title_en: Optional[str] = Field(None, max_length=160)
    cohort_title_ar: Optional[str] = Field(None, max_length=160)
    start_date: Optional[str] = None
    start_date_ar: Optional[str] = None
    schedule_en: Optional[str] = None
    schedule_ar: Optional[str] = None
    price_label: Optional[str] = None
    price_label_ar: Optional[str] = None
    seats_total: Optional[int] = Field(None, ge=1, le=500)
    meeting_url: Optional[str] = None
    whatsapp_contact: Optional[str] = None


def serialize_enrollment(e: Enrollment) -> dict:
    return {
        "id": e.id,
        "full_name": e.full_name,
        "email": e.email,
        "phone": e.phone,
        "country": e.country,
        "preferred_lang": e.preferred_lang,
        "experience_level": e.experience_level,
        "goal": e.goal,
        "cohort_name": e.cohort_name,
        "status": e.status,
        "notes": e.notes,
        "created_at": e.created_at.isoformat() if e.created_at else None,
    }


@router.post("/api/enrollments", status_code=201)
def create_enrollment(payload: EnrollmentCreate, db: Session = Depends(get_db)):
    cohort = db.query(CohortSettings).first()
    cohort_name = cohort.cohort_title_en if cohort else "Cohort 1 — Live Online"
    entry = Enrollment(
        full_name=payload.full_name.strip(),
        email=payload.email.lower().strip(),
        phone=payload.phone.strip() if payload.phone else None,
        country=payload.country.strip() if payload.country else None,
        preferred_lang=payload.preferred_lang,
        experience_level=payload.experience_level,
        goal=payload.goal.strip() if payload.goal else None,
        cohort_name=cohort_name,
        status="new",
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return serialize_enrollment(entry)


@router.get("/api/admin/enrollments")
def list_enrollments(
    status: Optional[str] = None,
    search: Optional[str] = None,
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(Enrollment)
    if status and status != "all":
        q = q.filter(Enrollment.status == status)
    if search:
        term = f"%{search.strip()}%"
        q = q.filter(
            (Enrollment.full_name.ilike(term))
            | (Enrollment.email.ilike(term))
            | (Enrollment.country.ilike(term))
        )
    rows = q.order_by(Enrollment.created_at.desc()).all()
    all_rows = db.query(Enrollment).all()
    summary = {
        "total": len(all_rows),
        "new": sum(1 for r in all_rows if r.status == "new"),
        "contacted": sum(1 for r in all_rows if r.status == "contacted"),
        "confirmed": sum(1 for r in all_rows if r.status == "confirmed"),
        "paid": sum(1 for r in all_rows if r.status == "paid"),
    }
    return {
        "summary": summary,
        "enrollments": [serialize_enrollment(r) for r in rows],
    }


@router.patch("/api/admin/enrollments/{enrollment_id}")
def update_enrollment(
    enrollment_id: int,
    payload: EnrollmentUpdate,
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    entry = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    if payload.status is not None:
        entry.status = payload.status
    if payload.notes is not None:
        entry.notes = payload.notes
    db.commit()
    db.refresh(entry)
    return serialize_enrollment(entry)


@router.delete("/api/admin/enrollments/{enrollment_id}")
def delete_enrollment(
    enrollment_id: int,
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    entry = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    db.delete(entry)
    db.commit()
    return {"deleted": True, "id": enrollment_id}


def _csv_safe(value: Optional[str]) -> str:
    text = "" if value is None else str(value)
    if text and text[0] in ("=", "+", "-", "@", "\t", "\r"):
        return f"'{text}"
    return text


@router.get("/api/admin/enrollments/export.csv")
def export_enrollments_csv(
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    rows = db.query(Enrollment).order_by(Enrollment.created_at.desc()).all()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(
        ["ID", "Full Name", "Email", "Phone", "Country", "Language", "Level", "Status", "Goal", "Notes", "Created At"]
    )
    for r in rows:
        writer.writerow([
            r.id,
            _csv_safe(r.full_name),
            _csv_safe(r.email),
            _csv_safe(r.phone),
            _csv_safe(r.country),
            _csv_safe(r.preferred_lang),
            _csv_safe(r.experience_level),
            _csv_safe(r.status),
            _csv_safe(r.goal),
            _csv_safe(r.notes),
            r.created_at.isoformat() if r.created_at else "",
        ])
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=cohort-enrollments.csv"},
    )


@router.get("/api/admin/cohort-settings")
def get_cohort_settings(
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    cohort = db.query(CohortSettings).first()
    if not cohort:
        cohort = CohortSettings()
        db.add(cohort)
        db.commit()
        db.refresh(cohort)
    return {
        "brand_en": cohort.brand_en,
        "brand_ar": cohort.brand_ar,
        "cohort_title_en": cohort.cohort_title_en,
        "cohort_title_ar": cohort.cohort_title_ar,
        "start_date": cohort.start_date,
        "start_date_ar": cohort.start_date_ar,
        "schedule_en": cohort.schedule_en,
        "schedule_ar": cohort.schedule_ar,
        "price_label": cohort.price_label,
        "price_label_ar": cohort.price_label_ar,
        "seats_total": cohort.seats_total,
        "meeting_url": cohort.meeting_url,
        "whatsapp_contact": cohort.whatsapp_contact,
    }


@router.put("/api/admin/cohort-settings")
def update_cohort_settings(
    payload: CohortSettingsUpdate,
    _: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    cohort = db.query(CohortSettings).first()
    if not cohort:
        cohort = CohortSettings()
        db.add(cohort)
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(cohort, field, value)
    db.commit()
    db.refresh(cohort)
    return get_cohort_settings(_, db)
