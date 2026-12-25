
from fastapi import FastAPI
from students import router as students_router

app = FastAPI()

app.include_router(students_router)
