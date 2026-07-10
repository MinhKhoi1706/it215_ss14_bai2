from fastapi import FastAPI
from bai2.app.routers.student import router as student_router
from bai2.app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(student_router)
