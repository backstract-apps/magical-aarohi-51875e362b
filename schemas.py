from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    instructor_id: Optional[int]=None


class ReadCourses(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    instructor_id: Optional[int]=None
    class Config:
        from_attributes = True


class Instructors(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadInstructors(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    enrollment_id: Optional[int]=None
    grade: Optional[str]=None


class ReadGrades(BaseModel):
    enrollment_id: Optional[int]=None
    grade: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    instructor_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    instructor_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostInstructors(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutInstructorsInstructorId(BaseModel):
    instructor_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutEnrollmentsEnrollmentId(BaseModel):
    enrollment_id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostGrades(BaseModel):
    enrollment_id: Optional[int]=None
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PutGradesGradeId(BaseModel):
    grade_id: Optional[int]=None
    enrollment_id: Optional[int]=None
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None

    class Config:
        from_attributes = True

