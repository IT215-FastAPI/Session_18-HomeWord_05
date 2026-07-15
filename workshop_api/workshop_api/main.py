from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from sqlalchemy.exc import IntegrityError

from database import init_db
from response_utils import build_response
from exceptions import NotFoundException, BadRequestException
import models
from routers import student_router, workshop_router, registration_router

init_db()

app = FastAPI(title="Workshop Registration API")

app.include_router(student_router.router)
app.include_router(workshop_router.router)
app.include_router(registration_router.router)


@app.exception_handler(NotFoundException)
def handle_not_found(request: Request, exc: NotFoundException):
    return build_response(
        404, exc.message, error="Not Found", path=str(request.url.path)
    )


@app.exception_handler(BadRequestException)
def handle_bad_request(request: Request, exc: BadRequestException):
    return build_response(
        400, exc.message, error="Bad Request", path=str(request.url.path)
    )


@app.exception_handler(StarletteHTTPException)
def handle_http_exception(request: Request, exc: StarletteHTTPException):
    return build_response(
        exc.status_code,
        str(exc.detail),
        error="HTTP Error",
        path=str(request.url.path)
    )


@app.exception_handler(RequestValidationError)
def handle_validation_error(request: Request, exc: RequestValidationError):
    return build_response(
        422,
        "Dữ liệu đầu vào không hợp lệ",
        error=exc.errors(),
        path=str(request.url.path)
    )


@app.exception_handler(IntegrityError)
def handle_integrity_error(request: Request, exc: IntegrityError):
    return build_response(
        400,
        "Vi phạm ràng buộc dữ liệu",
        error=str(exc.orig),
        path=str(request.url.path)
    )
