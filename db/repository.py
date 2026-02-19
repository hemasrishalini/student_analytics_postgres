from db.connection import get_db
from psycopg2.extras import RealDictCursor



def get_all_students(limit, offset):#offset doubt
	conn = get_db()
	cur = conn.cursor(cursor_factory=RealDictCursor)#sql laa dictonary ah varnum illana tuple ah varum

	cur.execute("select id, name, age, gender, city from students order by id limit %s offset %s",[limit, offset])
	partial_data = cur.fetchall()
	print(partial_data)

	cur.execute("select count(*) as total from students")
	res = cur.fetchone()
	print(res)
	total = res["total"] #coulum name is total in 12th line , so given here 
	print(total)

	cur.close()
	conn.close()
	return total, partial_data

def get_student_by_id(student_id):
	conn = get_db()
	cur = conn.cursor(cursor_factory=RealDictCursor)

	cur.execute("select id, name, age, gender, city from students where id = %s",(student_id,))
	result = cur.fetchone()
	print(result)

	cur.close()
	conn.close()
	return result

def get_enrollments_for_student(student_id):
	conn = get_db()
	cur = conn.cursor(cursor_factory=RealDictCursor)

	cur.execute("select course_name, score, enrollment_date from enrollments where student_id = %s",(student_id,))
	result = cur.fetchall()
	print(result)

	cur.close()
	conn.close()
	return result


def insert_student(name, age, gender, city): #doubt
	
	conn = get_db()
	cur = conn.cursor(cursor_factory=RealDictCursor)

	cur.execute(
    	"INSERT INTO students(name, age, gender, city) VALUES (%s, %s, %s, %s) RETURNING id",
    (name, age, gender, city))
	new_id = cur.fetchone()["id"]
	conn.commit()
	cur.close()
	conn.close()
	
	return new_id


def insert_enrollment(student_id, course_name, score, enrollment_date):
	
	conn = get_db()
	cur = conn.cursor()

	cur.execute(
    	"INSERT INTO enrollments(student_id, course_name, score, enrollment_date) VALUES (%s, %s, %s, %s) RETURNING id",(student_id, course_name, score, enrollment_date))
	new_id = cur.fetchone()["id"]
	conn.commit()
	cur.close()
	conn.close()
	
	return new_id


def get_course_analytics():
	conn = get_db()
	cur = conn.cursor(cursor_factory=RealDictCursor)

	cur.execute("select course_name, count(*) as student_count, avg(score) as average_score from enrollments group by course_name")
	result = cur.fetchall()
	print(result)
	cur.close()
	conn.close()
	
	return result


def get_summary_analytics():
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("select count(*) as total_students from students")
    total_students = cur.fetchone()["total_students"] #doubt

    cur.execute("select distinct city from students")
    unique_cities = cur.fetchall()
    cities = [row["city"] for row in unique_cities]

    cur.execute("""
        select course_name, count(*) as count 
        from enrollments 
        group by course_name 
        order by count desc 
        LIMIT 1
    """)
    row = cur.fetchone()

    if row:
        top_course = {
            "course_name": row["course_name"],
            "count": row["count"]
        }
    else:
        top_course = None

    cur.execute("select avg(score) as average_score from enrollments")
    average_score = cur.fetchone()["average_score"]

    cur.close()
    conn.close()

    return {
        "total_students": total_students,
        "cities": cities,
        "top_course": top_course,
        "average_score": average_score
    }



def search_student(city=None, min_score=None):
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    query = """
        SELECT 
            s.name AS student_name,
            e.course_name,
            e.score,
            s.city
        FROM students s
        JOIN enrollments e ON s.id = e.student_id
        WHERE 1 = 1
    """

    params = []

    if city:
        query += " AND s.city = %s" #doubt
        params.append(city)

    if min_score:
        query += " AND e.score >= %s"
        params.append(min_score)

    print(query)
    print(params)
    cur.execute(query, tuple(params))#doubt
    result = cur.fetchall()
    print(result)

    cur.close()
    conn.close()

    return result