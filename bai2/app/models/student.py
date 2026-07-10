from sqlalchemy import Column, Float, Integer, String
from bai2.app.database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    major = Column(String(255), nullable=False)
    gpa = Column(Float, nullable=False)
