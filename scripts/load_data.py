import random
from datetime import datetime, timedelta
from db.connection import get_db


num_students = 50
min_courses_per_student = 1
max_courses_per_student = 3

first_names = ["Arjun", "Priya", "Rahul", "Kavya", "Vikram", "Sahana",
    "Manoj", "Divya", "Suresh", "Anitha", "Rohit", "Meera",
    "Varun", "Sindhu", "Tarun", "Nisha", "Ravi", "Bhavana",]

last_names = ["Reddy", "Sharma", "Kumar", "Naidu", "Verma", "Gupta",
    "Nair", "Chowdary", "Shetty", "Iyer"]

def generate_random_name():
	return random.choice(first_names)+ " " + random.choice(last_names)

cities = ["Chennai", "Bangalore", "Hyderabad", "Mumbai", "Delhi"]

courses = ["Python", "SQL", "Java", "Machine Learning", "Data Engineering","Cloud", "React", "NodeJS", "C++"]

def random_date():
	start = datetime(2023, 1, 1)
	days_offset = random.randint(1, 365)
	return(start + timedelta(days=days_offset)).date().isoformat()


def load_sample_data():
	conn = get_db()
	cur = conn.cursor()

	print(f"Inserting {num_students} students...")

	student_ids = []

	for i in range(num_students):
		name = generate_random_name()
		age = random.randint(18, 30)
		gender = random.choice(["M", "F"])
		city = random.choice(cities)

		cur.execute("INSERT INTO students(name, age, gender, city) VALUES (%s, %s, %s, %s) RETURNING id",(name, age, gender, city))

		student_ids.append(cur.fetchone()[0])


	conn.commit()
	print(f"{len(student_ids)} students inserted.")

	print("Inserting enrollments...")


	for sid in student_ids:
		enroll_count = random.randint(min_courses_per_student, max_courses_per_student)
		for j in range(enroll_count):
			course = random.choice(courses)
			score = random.randint(50, 100)
			date = random_date()

			cur.execute("INSERT INTO enrollments(student_id, course_name, score, enrollment_date) VALUES (%s, %s, %s, %s)",
                (sid, course, score, date))

	conn.commit(
)	cur.close()
	conn.close()

	print("Enrollments inserted successfully!")
	print("Data loading completed.")


if __name__ == "__main__":
    load_sample_data()