from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from backend.database import SessionLocal
from backend.models import Calculation
from backend.routes.auth import get_current_user
from backend.models import User


router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class CalculationRequest(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    expression: str = Field(min_length=1, max_length=500)
    result: str = Field(min_length=1, max_length=200)


@router.post("/", status_code=201)
def save_calculation(
    data: CalculationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_calculation = Calculation(
        title=data.title,
        expression=data.expression,
        result=data.result,
        user_id=current_user.id
    )

    db.add(new_calculation)
    db.commit()
    db.refresh(new_calculation)

    return {
        "status": "success",
        "message": "Calculation saved successfully",
        "data": {
            "id": new_calculation.id,
            "title": new_calculation.title,
            "expression": new_calculation.expression,
            "result": new_calculation.result,
            "created_at": new_calculation.created_at
        }
    }


@router.get("/")
def get_calculations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    records = db.query(Calculation).filter(
        Calculation.user_id == current_user.id
    ).order_by(Calculation.created_at.desc()).all()

    return {
        "status": "success",
        "message": "Calculations retrieved successfully",
        "data": records
    }


@router.delete("/{calculation_id}")
def delete_calculation(
    calculation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    record = db.query(Calculation).filter(
        Calculation.id == calculation_id,
        Calculation.user_id == current_user.id
    ).first()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Calculation not found"
        )

    db.delete(record)
    db.commit()

    return {
        "status": "success",
        "message": "Calculation deleted successfully",
        "data": None
    }
