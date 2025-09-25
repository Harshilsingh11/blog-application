from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from sqlalchemy.orm import declarative_base
Base = declarative_base

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    duration_months = Column(Integer)  
    batches = relationship("Batch", back_populates="course")


class Batch(Base):
    __tablename__ = "batches"
   
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"))
    course = relationship("Course", back_populates="batches")
    students = relationship("Student", back_populates="batch")


class Student(Base):
    __tablename__ = "students"
   
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    mobile = Column(String, unique=True)
    batch_id = Column(Integer, ForeignKey("batches.id"))
    batch = relationship("Batch", back_populates="students")
    fees = relationship("Fee", back_populates="student")


class Fee(Base):
    __tablename__ = "fees"
   
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    total_amount = Column(Float)
    paid_amount = Column(Float, default=0.0)
    due_date = Column(Date)
    student = relationship("Student", back_populates="fees")
