from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
import schemas
import services
from database import get_db

router = APIRouter(prefix="/students",tags=["Students"])

@router.get("",response_model=schemas.StudentListResponse,status_code=status.HTTP_200_OK)
def get_all_students(db: Session = Depends(get_db)):
    return services.get_all_students(db)
@router.post("",response_model=schemas.StudentCreateResponse,status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate,db: Session = Depends(get_db)):
    return services.create_student(student, db)