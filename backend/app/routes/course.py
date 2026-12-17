from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from ..config import settings
from ..database import get_db
from ..models import CohortSettings, Enrollment, User
from ..auth import get_current_user
from ..content_data import (
    CURRICULUM_WEEKS,
    SETUP_GUIDES,
    PROMPT_PLAYBOOK,
    CASE_STUDIES,
    DOWNLOADABLE_DOCS,
)

router = APIRouter(prefix="/api/course", tags=["course"])

CONTENT_ROOT = Path(__file__).resolve().parent.parent.parent.parent / "course-content"


def serialize_cohort(cohort: CohortSettings, enrolled_count: int) -> dict:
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
        "seats_taken": enrolled_count,
        "seats_left": max(0, cohort.seats_total - enrolled_count),
        "whatsapp_contact": cohort.whatsapp_contact,
    }


@router.get("/public")
def get_public_course_info(db: Session = Depends(get_db)):
    cohort = db.query(CohortSettings).first()
    if not cohort:
        cohort = CohortSettings()
    enrolled_count = (
        db.query(Enrollment)
        .filter(Enrollment.status.in_(["confirmed", "paid"]))
        .count()
    )
    return {
        "cohort": serialize_cohort(cohort, enrolled_count),
        "curriculum": CURRICULUM_WEEKS,
        "case_studies": CASE_STUDIES,
    }


@router.get("/portal")
def get_portal_content(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cohort = db.query(CohortSettings).first()
    if not cohort:
        cohort = CohortSettings()
    enrolled_count = (
        db.query(Enrollment)
        .filter(Enrollment.status.in_(["confirmed", "paid"]))
        .count()
    )
    cohort_data = serialize_cohort(cohort, enrolled_count)
    is_demo_student = current_user.email.lower() == settings.demo_student_email.lower().strip()
    if current_user.role == "admin" or not is_demo_student:
        cohort_data["meeting_url"] = cohort.meeting_url
    return {
        "cohort": cohort_data,
        "curriculum": CURRICULUM_WEEKS,
        "setup_guides": SETUP_GUIDES,
        "prompts": PROMPT_PLAYBOOK,
        "case_studies": CASE_STUDIES,
        "downloads": DOWNLOADABLE_DOCS,
    }


@router.get("/download/{doc_id}")
def download_document(
    doc_id: str,
    current_user: User = Depends(get_current_user),
):
    doc = next((d for d in DOWNLOADABLE_DOCS if d["id"] == doc_id), None)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    file_path = (CONTENT_ROOT / doc["path"]).resolve()
    if not file_path.exists() or CONTENT_ROOT.resolve() not in file_path.parents:
        raise HTTPException(status_code=404, detail="File not found on server")
    return FileResponse(
        path=str(file_path),
        filename=doc["filename"],
        media_type="text/markdown; charset=utf-8" if doc["filename"].endswith(".md") else "text/plain; charset=utf-8",
    )
