from sqlalchemy.orm import Session
import models

def get_classroom_by_id(class_id: int, db: Session):
    return (db.query(models.Classroom).filter(models.Classroom.id == class_id).first())