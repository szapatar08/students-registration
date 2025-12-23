import functions

students = []

while True:
    try:
        system = int(input("1 - Register a student\n2 - Search a student\n3 - General avarage\n4 - Show all students\n5 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 5:
            print("Enter a valid value\n")
        else:
            if system == 1:
                student_name = input("Enter the name of the student: ").lower()
                student_age = int(input("Enter the age of the student: "))
                student_grade = float(input("Enter the grade of the student: "))
                while student_grade > 11:
                    print("The grade has to be between 1 - 10")
                    student_grade = float(input("Enter the grade of the student: "))
                functions.students.registation(students,student_name,student_age,student_grade)
            elif system == 2:
                if functions.verifications.not_empthy(students):
                    student_name = input("Enter the name of the student you want to search: ").lower()
                    functions.students.show(students,True,"name",student_name)
                    print("")
            elif system == 3:
                if functions.verifications.not_empthy(students):
                    functions.students.average(students)
            elif system == 4:
                if functions.verifications.not_empthy(students):
                    functions.students.show(students,False,None,None)
                    print("")
            else:
                break
    except:
        print("Enter a valid value\n")