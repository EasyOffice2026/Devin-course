from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import StudentProgress, User
from ..auth import get_current_user

router = APIRouter(prefix="/api/progress", tags=["progress"])


class ProgressToggle(BaseModel):
    completed: bool = True


@router.get("")
def get_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(StudentProgress)
        .filter(StudentProgress.user_id == current_user.id, StudentProgress.completed == True)  # noqa: E712
        .all()
    )
    return {"completed_sessions": [r.session_id for r in rows]}


@router.post("/{session_id}")
def set_session_progress(
    session_id: str,
    payload: ProgressToggle,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    row = (
        db.query(StudentProgress)
        .filter(
            StudentProgress.user_id == current_user.id,
            StudentProgress.session_id == session_id,
        )
        .first()
    )
    if row:
        row.completed = payload.completed
    else:
        row = StudentProgress(
            user_id=current_user.id,
            session_id=session_id,
            completed=payload.completed,
        )
        db.add(row)
    db.commit()
    return get_progress(current_user, db)
