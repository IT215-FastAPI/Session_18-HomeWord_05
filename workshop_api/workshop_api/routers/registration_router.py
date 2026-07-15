from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from database import get_db
from schemas import RegistrationCreate, RegistrationResponse
from response_utils import build_response
from services import registration_service

router = APIRouter(tags=["Registrations"])


@router.post("/registrations", status_code=201)
def create_registration(
    data: RegistrationCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    registration = registration_service.create_registration(db, data)
    response_data = RegistrationResponse.model_validate(registration)
    return build_response(
        201, "Đăng ký workshop thành công",
        data=response_data, path=str(request.url.path)
    )


@router.put("/registrations/{registration_id}")
def cancel_registration(
    registration_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    registration = registration_service.cancel_registration(db, registration_id)
    response_data = RegistrationResponse.model_validate(registration)
    return build_response(
        200, "Hủy đăng ký thành công",
        data=response_data, path=str(request.url.path)
    )
