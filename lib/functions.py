from models import Course,Student,Enrollment

def list_all_courses():
    print(Course.read_all())
    # for course in Course.all_courses:
    #     print(course)

    #     pass
    pass

def create_course(name="Test Course2",duration="Test2",fee="Test2"):
    new_course = Course(name,duration,fee)
    new_course.save_to_json()

def view_course_details(course_name):
    for course in Course.all_courses:
        if course.name == course_name:
            print(f'Course Name: {course.name}\nCourse Duration:{course.duration}\nCourse Charges: {course.fees}')
            return
    print("Course Not Found")
    return

def list_all_students():
    # print([student for student in Student.all_students])
    print(Student.read_from_json())
    pass

def create_student():
    name = input("enter Student Name: ")
    email = input("Enter Student Email: ")
    id = input("enter student id")
    new_student = Student(name=name,email=email,id=id)
    print(f'{new_student} created Successfully')

def enroll_student(student_name,course_name):
    print(Student.read_from_json())
    for student in Student.read_from_json():
        print(student.name,"Line 32")
        if student.name == student_name:
            student_inst = student
        else:
            raise ValueError("Student not found")
    new_enrollment = Enrollment(student_inst,"course1")
    print(f'{new_enrollment} created successfully!')

# list_all_courses()
