from sqlalchemy import Integer,String,Column,ForeignKey
from sqlalchemy.orm import relationship
from database import Base
class Students(Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    age = Column(Integer)
    courses = relationship("Courses",back_populates="student")
class Courses(Base):
    __tablename__ = "courses"
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    duration = Column(Integer)
    student_id = Column(Integer,ForeignKey("students.id"))
    student = relationship("Students",back_populates="courses")
    