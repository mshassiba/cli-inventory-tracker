import os

FILE = "database.txt"

db = {}

def load_database():
    if not os.path.exists(FILE):
        return db

    with open(FILE, "r") as f:
        for line in f:
            if line.strip():
                name, grades = line.strip().split(":")
                db[name] = [float(g) for g in grades.split(",") if g]

    return db


def save_database():
    with open(FILE, "w") as f:
        for name, grades in db.items():
            grade_str = ",".join(map(str, grades))
            f.write(f"{name}:{grade_str}\n")


def get_student_name():
    return input("enter student name: ").strip().replace(":", "")


def get_grade():
    while True:
        try:
            return float(input("enter student grade: "))
        except ValueError:
            print("Invalid grade. Enter a number.")


def add_student():
    name = get_student_name()

    if name in db:
        print("Student already exists.")
        return

    db[name] = []
    save_database()
    print("Student added.")


def add_grade():
    name = get_student_name()

    if name not in db:
        print("No matching student.")
        return

    grade = get_grade()
    db[name].append(grade)

    save_database()
    print("Grade added.")


def calculate_average():

    if not db:
        print("No student records found.")
        return

    for name, grades in db.items():

        if grades:
            avg = sum(grades) / len(grades)
            print(f"{name}:{','.join(map(str, grades))} ==> average: {avg}")
        else:
            print(f"{name}: ==> No grades yet")


def delete_database():
    open(FILE, "w").close()