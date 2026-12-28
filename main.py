from config import APP_NAME
from fastapi import FastAPI
from students import router as students_router

app = app = FastAPI(title=APP_NAME)

app.include_router(students_router)
