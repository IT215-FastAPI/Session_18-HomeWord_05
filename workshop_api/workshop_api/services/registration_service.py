from datetime import datetime
from sqlalchemy.orm import Session
from models import Student, Workshop, Registration
from schemas import RegistrationCreate
from exceptions import (
    StudentNotFoundException,
    WorkshopNotFoundException,
    RegistrationNotFoundException,
    StudentInactiveException,
    WorkshopClosedException,
    WorkshopAlreadyStartedException,
    WorkshopFullException,
    DuplicateRegistrationException,
    RegistrationAlreadyCancelledException
)


def create_registration(db: Session, data: RegistrationCreate) -> Registration:
    student = (
        db.query(Student)
        .filter(Student.id == data.student_id)
        .first()
    )
    if student is None:
        raise StudentNotFoundException(data.student_id)

    if student.status != "ACTIVE":
        raise StudentInactiveException()

    workshop = (
        db.query(Workshop)
        .filter(Workshop.id == data.workshop_id)
        .first()
    )
    if workshop is None:
        raise WorkshopNotFoundException(data.workshop_id)

    if workshop.status != "OPEN":
        raise WorkshopClosedException()

    if workshop.start_time <= datetime.now():
        raise WorkshopAlreadyStartedException()

    duplicate = (
        db.query(Registration)
        .filter(
            Registration.student_id == data.student_id,
            Registration.workshop_id == data.workshop_id,
            Registration.status == "REGISTERED"
        )
        .first()
    )
    if duplicate is not None:
        raise DuplicateRegistrationException()

    current_count = (
        db.query(Registration)
        .filter(
            Registration.workshop_id == data.workshop_id,
            Registration.status == "REGISTERED"
        )
        .count()
    )
    if current_count >= workshop.maximum_participants:
        raise WorkshopFullException()

    registration = Registration(
        student_id=data.student_id,
        workshop_id=data.workshop_id,
        status="REGISTERED"
    )
    db.add(registration)
    db.commit()
    db.refresh(registration)
    return registration


def cancel_registration(db: Session, registration_id: int) -> Registration:
    registration = (
        db.query(Registration)
        .filter(Registration.id == registration_id)
        .first()
    )
    if registration is None:
        raise RegistrationNotFoundException(registration_id)

    if registration.status == "CANCELLED":
        raise RegistrationAlreadyCancelledException()

    registration.status = "CANCELLED"
    db.commit()
    db.refresh(registration)
    return registration
