from pydantic import BaseModel, Field
from typing import List
from schemas.classroom_schema import ClassroomResponse

class StudentCreate(BaseModel):
    student_code: str = Field(min_length=3, max_length=20)
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    class_id: int = Field(ge=1)

class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    classroom: ClassroomResponse
    class Config:
        from_attributes = True

class StudentListResponse(BaseModel):
    statusCode: int
    message: str
    data: List[StudentResponse]
    error: str | None = None
    path: str

class StudentCreateResponse(BaseModel):
    statusCode: int
    message: str
    data: StudentResponse
    error: str | None = None
    path: str