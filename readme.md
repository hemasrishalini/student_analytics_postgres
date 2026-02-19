python3 -m venv .venv
ls
ls -a
source .venv/bin/activate
dependencies i stored in requirement.txt then
pip uninstall mysql-connector-python
pip install psycopg2-binary
pip freeze > requirements.txt(Save all installed Python packages into a file called requirements.txt)
cat requirements.txt(Display what is inside the file requirements.txt)
which python(current path)
sudo -u postgres psql
enter password Qqwe!123
CREATE DATABASE student_analytics_postgres;
ALTER USER student_user WITH PASSWORD 'Qqwe!123';
GRANT ALL PRIVILEGES ON DATABASE student_analytics_postgres TO student_user;
\q
psql -U student_user -d student_analytics_postgres -h localhost
enter password Qqwe!123
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    city VARCHAR(100)
);

CREATE TABLE enrollments (
    id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(id) ON DELETE CASCADE,
    course_name VARCHAR(100),
    score INT,
    enrollment_date DATE
);


.env (previously password stored in config.py i am going push this code to github ... in github anyone can see our data ... so i create this file to prevent data loss.....This file contains passwords, API keys, database credentials.❌ Never upload it to GitHub
Hackers scan GitHub in seconds.)
.gitignore(So .gitignore protects your secrets.)
.git
.git status(Your .gitignore worked correctly because:.env is not showing
.venv/ is not showing
__pycache__/ is not showing)