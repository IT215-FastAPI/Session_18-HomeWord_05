from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from database import get_db
from schemas import WorkshopCreate, WorkshopResponse, WorkshopStudentsResponse, StudentBrief
from response_utils import build_response
from services import workshop_service

router = APIRouter(tags=["Workshops"])


@router.post("/workshops", status_code=201)
def create_workshop(
    data: WorkshopCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    workshop = workshop_service.create_workshop(db, data)
    response_data = WorkshopResponse.model_validate(workshop)
    return build_response(
        201, "Tạo workshop thành công",
        data=response_data, path=str(request.url.path)
    )


@router.get("/workshops")
def get_workshops(request: Request, db: Session = Depends(get_db)):
    workshops = workshop_service.get_all_workshops(db)
    response_data = [WorkshopResponse.model_validate(w) for w in workshops]
    return build_response(
        200, "Lấy danh sách workshop thành công",
        data=response_data, path=str(request.url.path)
    )


@router.get("/workshops/{workshop_id}")
def get_workshop_detail(
    workshop_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    workshop = workshop_service.get_workshop_detail(db, workshop_id)
    response_data = WorkshopResponse.model_validate(workshop)
    return build_response(
        200, "Lấy chi tiết workshop thành công",
        data=response_data, path=str(request.url.path)
    )


@router.get("/workshops/{workshop_id}/students")
def get_workshop_students(
    workshop_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    workshop, students = workshop_service.get_students_of_workshop(db, workshop_id)
    response_data = WorkshopStudentsResponse(
        workshop_id=workshop.id,
        title=workshop.title,
        total_students=len(students),
        students=[StudentBrief.model_validate(s) for s in students]
    )
    return build_response(
        200, "Lấy danh sách sinh viên của workshop thành công",
        data=response_data, path=str(request.url.path)
    )
