from fastapi import FastAPI
from database import Base, engine,SessionLocal
from routers.student_router import router as student_router
from routers.classroom_router import router as classroom_router
import models

Base.metadata.create_all(bind=engine)

db = SessionLocal()
if db.query(models.Classroom).count() == 0:
    classroom1 = models.Classroom(
        class_code="CNTT01",
        class_name="Công nghệ thông tin 01"
    )
    classroom2 = models.Classroom(
        class_code="CNTT02",
        class_name="Công nghệ thông tin 02"
    )
    db.add(classroom1)
    db.add(classroom2)
    db.commit()
if db.query(models.Student).count() == 0:
    student1 = models.Student(
        student_code="SV001",
        full_name="Nguyễn Văn An",
        email="an@example.com",
        class_id=1
    )
    student2 = models.Student(
        student_code="SV002",
        full_name="Trần Minh Anh",
        email="minhanh@example.com",
        class_id=1
    )
    db.add(student1)
    db.add(student2)
    db.commit()
db.close()

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Student Management API đang hoạt động"}

app.include_router(student_router)
app.include_router(classroom_router)