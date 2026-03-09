import student_grade_manager

def main_menu():
    print("""
press s to add student 
press g to add grade
press c to calculate average
press d to delete all records 
press q to quit
          """)

while True:
    main_menu()
    option = str(input("please enter a valid option: "))
    match option:
        case 's':
            student_grade_manager.add_student()
        case 'g':
            student_grade_manager.add_grade()
        case 'c':
            student_grade_manager.calculate_average()
        case 'd':
            student_grade_manager.delete_database_txt()
        case 'q':
            exit()
        case _:
            print("Please enter a valid option !!")