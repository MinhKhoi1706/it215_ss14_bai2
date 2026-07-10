from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from bai2.app.schemas.student import StudentCreate, StudentOut, StudentUpdate
from bai2.app.services.student import create_student, delete_student, get_student, get_students, update_student
from bai2.app.database import get_db

router = APIRouter(prefix="/students", tags=["students"])


@router.get("/", response_model=list[StudentOut])
def read_students(db: Session = Depends(get_db)):
    return get_students(db)


@router.get("/{student_id}", response_model=StudentOut)
def read_student(student_id: int, db: Session = Depends(get_db)):
    return get_student(db, student_id)


@router.post("/", response_model=StudentOut)
def create_new_student(student: StudentCreate, db: Session = Depends(get_db)):
    return create_student(db, student)


@router.put("/{student_id}", response_model=StudentOut)
def edit_student(student_id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    return update_student(db, student_id, student)


@router.delete("/{student_id}")
def remove_student(student_id: int, db: Session = Depends(get_db)):
    delete_student(db, student_id)
    return {"detail": "Student deleted"}
