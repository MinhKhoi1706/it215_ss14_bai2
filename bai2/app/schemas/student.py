from pydantic import BaseModel, EmailStr


class StudentBase(BaseModel):
    full_name: str
    email: EmailStr
    major: str
    gpa: float


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentOut(StudentBase):
    id: int

    class Config:
        orm_mode = True
