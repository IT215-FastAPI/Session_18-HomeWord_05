from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentResponse, StudentWorkshopsResponse, WorkshopBrief
from response_utils import build_response
from services import student_service

router = APIRouter(tags=["Students"])


@router.post("/students", status_code=201)
def create_student(
    data: StudentCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    student = student_service.create_student(db, data)
    response_data = StudentResponse.model_validate(student)
    return build_response(
        201, "Tạo sinh viên thành công",
        data=response_data, path=str(request.url.path)
    )


@router.get("/students")
def get_students(request: Request, db: Session = Depends(get_db)):
    students = student_service.get_all_students(db)
    response_data = [StudentResponse.model_validate(s) for s in students]
    return build_response(
        200, "Lấy danh sách sinh viên thành công",
        data=response_data, path=str(request.url.path)
    )


@router.get("/students/{student_id}/workshops")
def get_student_workshops(
    student_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    student, workshops = student_service.get_workshops_of_student(db, student_id)
    response_data = StudentWorkshopsResponse(
        student_id=student.id,
        full_name=student.full_name,
        workshops=[WorkshopBrief.model_validate(w) for w in workshops]
    )
    return build_response(
        200, "Lấy danh sách workshop của sinh viên thành công",
        data=response_data, path=str(request.url.path)
    )
