from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from app.models.course_model import StudentModel,CourseModel,EnrollmentModel
from app.schemas.enrollment_schema import EnrollmentCreateDTO

def create_enrollment(db: Session, enrollment: EnrollmentCreateDTO):
    # 1. Kiểm tra tồn tại
    student = db.query(StudentModel).filter(StudentModel.id == enrollment.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")
        
    course = db.query(CourseModel).filter(CourseModel.id == enrollment.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Khóa học không tồn tại")
        
    # 2. Kiểm tra trạng thái
    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Sinh viên đang INACTIVE")
    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Khóa học đã đóng (CLOSED)")
        
    # 3. Kiểm tra trùng lặp
    existing = db.query(EnrollmentModel).filter(
        EnrollmentModel.student_id == enrollment.student_id,
        EnrollmentModel.course_id == enrollment.course_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Đã đăng ký khóa học này")
        
    # 4. Kiểm tra sức chứa
    count = db.query(EnrollmentModel).filter(EnrollmentModel.course_id == enrollment.course_id).count()
    if count >= course.max_students:
        raise HTTPException(status_code=400, detail="Khóa học đã đủ số lượng sinh viên")
        
    # 5. Lưu xuống DB an toàn theo chuẩn SQLAlchemyError
    try:
        new_enrollment = EnrollmentModel(
            student_id=enrollment.student_id,
            course_id=enrollment.course_id
        )
        db.add(new_enrollment)
        db.commit()
        db.refresh(new_enrollment)
        return new_enrollment
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi không xác định khi lưu đăng ký")

def get_student_courses(db: Session, student_id: int):
    # Dùng joinedload để gọi data 1 lần duy nhất, chuẩn tối ưu truy vấn
    student = db.query(StudentModel).options(
        joinedload(StudentModel.enrollments).joinedload(EnrollmentModel.course)
    ).filter(StudentModel.id == student_id).first()
    
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")
        
    course_list = [
        {"id": e.course.id, "name": e.course.name} 
        for e in student.enrollments
    ]
    
    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": course_list
    }