from pydantic import BaseModel
from datetime import datetime
from typing import List

# Dữ liệu đầu vào
class EnrollmentCreateDTO(BaseModel):
    student_id: int
    course_id: int

# Dữ liệu đầu ra cho bảng Enrollment
class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime
    
    class Config:
        from_attributes = True

# Các Class hỗ trợ cho API GET Courses
class CourseResponse(BaseModel):
    id: int
    name: str
    
    class Config:
        from_attributes = True

class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseResponse]
    
    class Config:
        from_attributes = True