from db.repository import( 
	get_all_students,
    get_student_by_id,
    get_enrollments_for_student,
    insert_student,
    insert_enrollment,
    get_course_analytics,
    get_summary_analytics,
    search_student
)

def get_students_service(limit=10, offset=0):
	total, students = get_all_students(limit, offset)
	return{
		"total": total,
        "limit": limit,
        "offset": offset,
        "students": students
	}

def get_student_profile_service(student_id):
    student = get_student_by_id(student_id)
    if not student: #doubt
        return None 

    enrollments = get_enrollments_for_student(student_id)
    student["courses"] = enrollments

    return student

def create_student_service(name, age, gender, city):
	new_id = insert_student(name, age, gender, city)
	return{
		"id": new_id,
        "message": "Student created successfully"
	}


def create_enrollment_service(student_id, course_name, score, enrollment_date):
	new_id = insert_enrollment(student_id, course_name, score, enrollment_date)
	return{
		"id": new_id,
        "message": "Enrollment created successfully"
	}

def analytics_courses_service(): #doubt
    data = get_course_analytics()

    analytics = {}

    for row in data:
        analytics[row["course_name"]] = {
            "student_count": row["student_count"],
            "average_score": float(row["average_score"])
        }

    return analytics


def analytics_summary_service():
    summary = get_summary_analytics()

    summary["average_score_overall"] = float(summary["average_score"])
    del summary["average_score"]

    return summary


def search_students_service(city=None, min_score=None):
    results = search_student(city, min_score)

    return {
        "filters": {
            "city": city,
            "min_score": min_score
        },
        "results": results
    }