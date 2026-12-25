from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=16, le=100)
    department: str = Field(min_length=2, max_length=30)


class StudentResponse(BaseModel):
    name: str
    age: int
    department: str