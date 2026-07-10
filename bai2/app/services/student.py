from sqlalchemy.orm import Session
from fastapi import HTTPException
from bai2.app.models.student import Student
from bai2.app.schemas.student import StudentCreate, StudentUpdate


def get_students(db: Session):
    return db.query(Student).all()


def get_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


def create_student(db: Session, student_data: StudentCreate):
    new_student = Student(
        full_name=student_data.full_name,
        email=student_data.email,
        major=student_data.major,
        gpa=student_data.gpa,
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


def update_student(db: Session, student_id: int, student_data: StudentUpdate):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student.full_name = student_data.full_name
    student.email = student_data.email
    student.major = student_data.major
    student.gpa = student_data.gpa
    db.commit()
    db.refresh(student)
    return student


def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return student
