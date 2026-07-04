import os
import re
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "students.txt")


class Student:
    def __init__(self, roll_no, name, email, marks):
        self.roll_no = roll_no
        self.name = name
        self.email = email
        self.marks = marks

    def __str__(self):
        return f"{self.roll_no},{self.name},{self.email},{self.marks}"


# Email Validation
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)


def load_students():
    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                roll_no, name, email, marks = line.split(",")
                students.append({
                    "roll_no": roll_no,
                    "name": name,
                    "email": email,
                    "marks": marks,
                })
    except FileNotFoundError:
        return []
    return students


# Save Student Data
def add_student(roll_no, name, email, marks):
    if not validate_email(email):
        raise ValueError("Invalid Email Format!")

    student = Student(roll_no, name, email, marks)

    with open(DATA_FILE, "a", encoding="utf-8") as file:
        file.write(str(student) + "\n")


@app.route('/', methods=['GET'])
def index():
    students = load_students()
    return render_template('index.html', students=students, error=None)


@app.route('/add_student', methods=['POST'])
def add_student_route():
    try:
        roll_no = request.form.get('roll')
        name = request.form.get('name')
        email = request.form.get('email')
        marks = request.form.get('marks')

        if not all([roll_no, name, email, marks]):
            raise ValueError("All fields are required")

        add_student(int(roll_no), name, email, float(marks))
        return redirect(url_for('index'))

    except ValueError as e:
        students = load_students()
        return render_template('index.html', students=students, error=str(e))


if __name__ == '__main__':
    app.run(debug=True)