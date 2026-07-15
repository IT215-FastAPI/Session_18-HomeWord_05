from sqlalchemy.orm import Session
from models import Workshop, Registration, Student
from schemas import WorkshopCreate
from exceptions import WorkshopNotFoundException


def create_workshop(db: Session, data: WorkshopCreate) -> Workshop:
    workshop = Workshop(
        title=data.title,
        description=data.description,
        maximum_participants=data.maximum_participants,
        status=data.status,
        start_time=data.start_time
    )
    db.add(workshop)
    db.commit()
    db.refresh(workshop)
    return workshop


def get_all_workshops(db: Session) -> list[Workshop]:
    return db.query(Workshop).order_by(Workshop.start_time).all()


def get_workshop_detail(db: Session, workshop_id: int) -> Workshop:
    workshop = (
        db.query(Workshop)
        .filter(Workshop.id == workshop_id)
        .first()
    )
    if workshop is None:
        raise WorkshopNotFoundException(workshop_id)
    return workshop


def get_students_of_workshop(db: Session, workshop_id: int) -> tuple[Workshop, list[Student]]:
    workshop = (
        db.query(Workshop)
        .filter(Workshop.id == workshop_id)
        .first()
    )
    if workshop is None:
        raise WorkshopNotFoundException(workshop_id)

    students = (
        db.query(Student)
        .join(Registration, Registration.student_id == Student.id)
        .filter(
            Registration.workshop_id == workshop_id,
            Registration.status == "REGISTERED",
            Student.status == "ACTIVE"
        )
        .distinct()
        .order_by(Student.full_name)
        .all()
    )
    return workshop, students
