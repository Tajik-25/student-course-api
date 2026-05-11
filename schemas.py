from pydantic import BaseModel
from typing import Optional
class Student(BaseModel):
    name:str
    age:int
class Course(BaseModel):
    title:str
    duration:int
    student_id:int
class StudentResponse(BaseModel):
    name:str
    age:int
class CourseResponse(BaseModel):
    title:str
    duration:int
class Update_Student(BaseModel):
    age:Optional[int]=None
    class Config:
        from_attributes = True
class Update_Course(BaseModel):
    duration:Optional[int]=None
    class Config:
        from_attributes = True
