from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

# 1. Bảng Student
class StudentModel(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20), default="ACTIVE")

    # Liên kết 1-N tới Enrollment
    enrollments = relationship("EnrollmentModel", back_populates="student")

# 2. Bảng Course
class CourseModel(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    max_students = Column(Integer, nullable=False)
    status = Column(String(20), default="OPEN")

    # Liên kết 1-N tới Enrollment
    enrollments = relationship("EnrollmentModel", back_populates="course")

# 3. Bảng Enrollment (Bảng trung gian có lưu thêm thời gian)
class EnrollmentModel(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    enrolled_at = Column(DateTime, default=datetime.now)

    # Liên kết ngược lại Student và Course
    student = relationship("StudentModel", back_populates="enrollments")
    course = relationship("CourseModel", back_populates="enrollments")

class EnrollmentModel(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    enrolled_at = Column(DateTime, default=datetime.now)

    student = relationship("StudentModel", back_populates="enrollments")
    course = relationship("CourseModel", back_populates="enrollments")