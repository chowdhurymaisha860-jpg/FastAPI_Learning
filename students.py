
from fastapi import APIRouter, HTTPException
from models import Student, StudentResponse
router = APIRouter(prefix="/students", tags=["Students"])
# Temporary storage
students = []

# GET endpoint
@router.get("/", response_model=list[StudentResponse])
def get_students():
    return students
# POST endpoint
@router.post(
    "/",
    response_model=StudentResponse,
    status_code=201,
    responses={201: {"description": "Student created successfully"}}
)
def create_student(student: Student):
    students.append(student.model_dump())

    return student

# PUT endpoint
@router.put("/{student_name}")
def update_student(student_name: str, updated_student: Student):

    for index, student in enumerate(students):
        if student["name"] == student_name:
            students[index] = updated_student.model_dump()

            return {
                "message": "Student updated successfully!",
                "student": students[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

# DELETE endpoint
@router.delete(
    "/{student_name}",
    responses={404: {"description": "Student not found"}}
)
def delete_student(student_name: str):
    for student in students:
        if student["name"] == student_name:
            students.remove(student)
            return {"message": "Student deleted successfully!"}

    raise HTTPException(status_code=404, detail="Student not found")