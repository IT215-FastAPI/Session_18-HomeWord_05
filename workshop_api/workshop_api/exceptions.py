class NotFoundException(Exception):
    message: str


class BadRequestException(Exception):
    message: str


class StudentNotFoundException(NotFoundException):
    def __init__(self, student_id: int):
        self.message = f"Sinh viên có id {student_id} không tồn tại"


class WorkshopNotFoundException(NotFoundException):
    def __init__(self, workshop_id: int):
        self.message = f"Workshop có id {workshop_id} không tồn tại"


class RegistrationNotFoundException(NotFoundException):
    def __init__(self, registration_id: int):
        self.message = f"Đăng ký có id {registration_id} không tồn tại"


class DuplicateStudentCodeException(BadRequestException):
    def __init__(self):
        self.message = "Mã sinh viên đã tồn tại"


class DuplicateEmailException(BadRequestException):
    def __init__(self):
        self.message = "Email đã tồn tại"


class StudentInactiveException(BadRequestException):
    def __init__(self):
        self.message = "Sinh viên không còn hoạt động, không thể đăng ký workshop"


class WorkshopClosedException(BadRequestException):
    def __init__(self):
        self.message = "Workshop đã đóng hoặc đã bị hủy, không thể đăng ký"


class WorkshopAlreadyStartedException(BadRequestException):
    def __init__(self):
        self.message = "Workshop đã bắt đầu, không thể đăng ký"


class WorkshopFullException(BadRequestException):
    def __init__(self):
        self.message = "Workshop đã đủ số lượng người tham gia"


class DuplicateRegistrationException(BadRequestException):
    def __init__(self):
        self.message = "Sinh viên đã đăng ký workshop này rồi"


class RegistrationAlreadyCancelledException(BadRequestException):
    def __init__(self):
        self.message = "Đăng ký này đã được hủy trước đó"
