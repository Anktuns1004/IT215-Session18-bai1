from fastapi import FastAPI, Depends, HTTPException
from database import Base, get_db, engine
from sqlalchemy.orm import Session
# from sqlalchemy import text
from app.models.course_model import StudentModel, CourseModel, EnrollmentModel
from bai1.app.routers.enrollment_service import enrollment_router


app = FastAPI(
    title="Get Root"
)

Base.metadata.create_all(bind=engine)

app.include_router(enrollment_router)

@app.get("/")
def get_root():
    return "Server đang khởi động"

