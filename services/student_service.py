from fastapi import HTTPException
from sqlalchemy.orm import Session
import models
import schemas

def get_all_students(db: Session):
    students = db.query(models.Student).all()
    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": students,
        "error": None,
        "path": "/students"
    }
def create_student(student: schemas.StudentCreate, db: Session):
    classroom = (db.query(models.Classroom).filter(models.Classroom.id == student.class_id).first())
    if classroom is None:
        raise HTTPException(
            status_code=404,
            detail={
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": "/students"
            }
        )
    check_student = (
        db.query(models.Student).filter(models.Student.student_code == student.student_code).first())
    if check_student:
        raise HTTPException(
            status_code=400,
            detail={
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": "/students"
            }
        )
    new_student = models.Student(**student.model_dump())
    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return {
            "statusCode": 201,
            "message": "Thêm mới sinh viên thành công!",
            "data": new_student,
            "error": None,
            "path": "/students"
        }
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500,detail="Lỗi hệ thống!")