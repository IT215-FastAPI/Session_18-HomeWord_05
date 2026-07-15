from sqlalchemy.orm import Session
from models import Student, Registration, Workshop
from schemas import StudentCreate
from exceptions import (
    StudentNotFoundException,
    DuplicateStudentCodeException,
    DuplicateEmailException
)


def create_student(db: Session, data: StudentCreate) -> Student:
    duplicate_code = (
        db.query(Student)
        .filter(Student.student_code == data.student_code)
        .first()
    )
    if duplicate_code is not None:
        raise DuplicateStudentCodeException()

    duplicate_email = (
        db.query(Student)
        .filter(Student.email == data.email)
        .first()
    )
    if duplicate_email is not None:
        raise DuplicateEmailException()

    student = Student(
        student_code=data.student_code,
        full_name=data.full_name,
        email=data.email,
        status=data.status
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def get_all_students(db: Session) -> list[Student]:
    return db.query(Student).order_by(Student.full_name).all()


def get_workshops_of_student(db: Session, student_id: int) -> tuple[Student, list[Workshop]]:
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )
    if student is None:
        raise StudentNotFoundException(student_id)

    workshops = (
        db.query(Workshop)
        .join(Registration, Registration.workshop_id == Workshop.id)
        .filter(
            Registration.student_id == student_id,
            Registration.status == "REGISTERED"
        )
        .distinct()
        .order_by(Workshop.start_time)
        .all()
    )
    return student, workshops
