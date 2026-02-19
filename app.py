from fastapi import FastAPI, HTTPException
from typing import Optional
from services.student_service import (
    get_students_service,
    get_student_profile_service,
    create_student_service,
    create_enrollment_service,
    analytics_courses_service,
    analytics_summary_service,
    search_students_service
)

app = FastAPI(title="Student Analytics postgres")



@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "Student Analytics API"
    }



@app.get("/students")
def get_students(limit: int = 10, offset: int = 0 ):#default value here , no need to enter in postman , if value is provider in postman  that value will override 
    return get_students_service(limit, offset)


@app.get("/students/{student_id}")#part of url
def get_student_profile(student_id: int):

    student = get_student_profile_service(student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.get("/create_student")
def create_student(name: str, age: int, gender: str, city: str):
    return create_student_service(name, age, gender, city)



@app.post("/enrollments")
def create_enrollment(student_id: int, course_name: str, score: int, enrollment_date: str):
    return create_enrollment_service(student_id, course_name, score, enrollment_date)


@app.get("/analytics/courses")
def course_analytics():
    return analytics_courses_service()



@app.get("/analytics/summary")
def analytics_summary():
    return analytics_summary_service()



@app.get("/students_search")#url param
def search_students(city: Optional[str] = None, min_score: Optional[int] = None):
    return search_students_service(city, min_score)
