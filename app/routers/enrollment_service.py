from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
import app.services.enrollment_service as enrollment_service
from app.schemas.enrollment_schema import EnrollmentCreateDTO, EnrollmentResponse, StudentCoursesResponse

# Không dùng prefix để endpoint bắt chính xác theo yêu cầu đề bài
enrollment_router = APIRouter(tags=["Enrollments"])

@enrollment_router.post("/enrollments", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreateDTO, db: Session = Depends(get_db)):
    return enrollment_service.create_enrollment(db, enrollment)

@enrollment_router.get("/students/{student_id}/courses", response_model=StudentCoursesResponse)
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    return enrollment_service.get_student_courses(db, student_id)