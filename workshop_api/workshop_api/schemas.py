from datetime import datetime
from pydantic import BaseModel, ConfigDict


class StudentCreate(BaseModel):
    student_code: str
    full_name: str
    email: str
    status: str = "ACTIVE"


class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    status: str
    model_config = ConfigDict(from_attributes=True)


class WorkshopCreate(BaseModel):
    title: str
    description: str | None = None
    maximum_participants: int
    status: str = "OPEN"
    start_time: datetime


class WorkshopResponse(BaseModel):
    id: int
    title: str
    description: str | None
    maximum_participants: int
    status: str
    start_time: datetime
    model_config = ConfigDict(from_attributes=True)


class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int


class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    status: str
    model_config = ConfigDict(from_attributes=True)


class WorkshopBrief(BaseModel):
    id: int
    title: str
    start_time: datetime
    model_config = ConfigDict(from_attributes=True)


class StudentWorkshopsResponse(BaseModel):
    student_id: int
    full_name: str
    workshops: list[WorkshopBrief]


class StudentBrief(BaseModel):
    id: int
    full_name: str
    email: str
    model_config = ConfigDict(from_attributes=True)


class WorkshopStudentsResponse(BaseModel):
    workshop_id: int
    title: str
    total_students: int
    students: list[StudentBrief]
