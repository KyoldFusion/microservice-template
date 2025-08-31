from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from uuid import UUID

from ..config.db import get_db
from ..models.Models import Application
from ..schemas.app import AppOut, AppUpdate, AppCreate
from ..security import current_sub

router = APIRouter(prefix="/app", tags=["application"])


@router.post("/create", response_model=AppOut, status_code=201)
def create_application(
        data: AppCreate,
        sub: str = Depends(current_sub),
        db: Session = Depends(get_db)
):
    row = Application(user_id=UUID(sub), company=data.company, job_role=data.job_role, applied=data.applied)
    db.add(row);
    db.commit();
    db.refresh(row)
    return AppOut(id=str(row.id), company=row.company, job_role=row.job_role, applied=row.applied)


@router.get("/get", response_model=list[AppOut])
def list_my_apps(sub: str = Depends(current_sub), db: Session = Depends(get_db)):
    rows = db.scalars(select(Application).where(Application.user_id == UUID(sub)).order_by(Application.company)).all()
    return [AppOut(id=str(r.id), company=r.company, job_role=r.job_role, applied=r.applied) for r in rows]
