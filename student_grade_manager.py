import os

FILE = "database.txt"

def get_student_name():
    return str(input("enter student name (: will be removed): ")).strip().replace(':','')

def get_grade():
    return float(input("enter student grade: "))

def is_student_exists(student_name = None):
    if student_name is None:
        return False
    
    with open(FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(':')
            if student_name == parts[0]:
                return True
    
    return False # No Student Available

def add_student():
    student_name = get_student_name()
    if is_student_exists(student_name):
        print('student already exists')
        return
    with open(FILE, 'a') as f:
        f.write(f"{student_name}:\n")

def add_grade():
    # get student name to determine the record to add grade to
    student_name = get_student_name()

    if not is_student_exists(student_name):
        print("No Matching Student")
        return

    # search for record and append grade into
    with open(FILE, 'r') as oldFile, open(f"{FILE}.temp", 'w') as newFile:
        for line in oldFile:
            parts = line.strip().split(":")
            if student_name == parts[0]:
                new_grade = get_grade()
                # append grade base no grade avail or there is before
                parts[1] = f"{new_grade}\n" if parts[1] == "" else f"{parts[1]},{new_grade}\n"
                newFile.write(f"{parts[0]}:{parts[1]}")
            else:
                newFile.write(line)
    
    os.replace(f"{FILE}.temp", f"{FILE}")


def calculate_average():
    output = ""
    with open(FILE, 'r') as f:
        for line in f:
            if line.strip():
                parts = line.strip().split(':')
                grades = [ float(g) for g in parts[1].split(',') if g ]
                if len(grades) > 0:
                    average = sum(grades)/len(grades)
                    output += f"{parts[0]}:{parts[1]} ==> average: {average}\n"
                else:
                    output += f"{parts[0]}: ==> No grades yet\n"
                
    print(output if output else "No student records found.")

def delete_database_txt():
    with open(FILE, 'w') as f:
        f.truncate(0)