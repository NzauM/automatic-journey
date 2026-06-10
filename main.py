import argparse
from lib.functions import list_all_courses,view_course_details,list_all_students,create_student,enroll_student,create_course

parser = argparse.ArgumentParser(prog="MY SCHOOL MANAGEMENT APP",description="Demo School Management Application")

subparsers = parser.add_subparsers(dest="user_command")

subparsers.add_parser('courses', help="List all courses")
course_parser = subparsers.add_parser('course-details',help="View Details for specified course")
course_parser.add_argument('course_name', help='Name of course to chek details for')

subparsers.add_parser('list-students', help="List all Students")
subparsers.add_parser('create-student',help="Create New Student")

enrollment_parser = subparsers.add_parser('create-enrollment')
enrollment_parser.add_argument('student_name')
enrollment_parser.add_argument('course_name')

args = parser.parse_args()


if args.user_command == 'courses':
    create_course()
elif args.user_command == 'course-details':
    view_course_details(course_name=args.course_name)
elif args.user_command == 'list-students':
    list_all_students()
elif args.user_command == 'create-student':
    create_student()
elif args.user_command == 'create-enrollment':
    enroll_student(args.student_name,args.course_name)




