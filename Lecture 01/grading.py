# You will find an advanced version of this in small projects.
def student_info():
    student_name = str(input("Enter student's name: ")).strip().title()
    first = student_name.split()[0]
    student_class = int(input(f"Enter {first}'s class: "))
    student = print(f"{student_name} class {student_class}")


def students_grade():
    grade = float(input("Enter studen's grade: "))
    if grade >= 100:
        print("A")
    elif grade >= 80:
        print("B")
    elif grade >= 70:
        print("C")
    elif grade >= 60:
        print("D")
    elif grade >= 50:
        print("E")
    else:
        print("FAIL!")


student_info()
students_grade()
