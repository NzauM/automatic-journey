import argparse

parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers()
teacherparser = subparsers.add_parser("teacher", help="Sign in as a Teacher")
teacherparser.add_argument("--square", type=int, help="Enter number to get its square")
teacherparser.add_argument("--name", help="Name of Teacher to add")

student_parser = subparsers.add_parser('student', help='sign in as student')
student_parser.add_argument("--echo", help="Echo the string you pass in the command")



args = parser.parse_args()
if args.name:
    print(f'Teacher {args.name} created!')
# if args.echo:
#     print(args.echo)
# if args.square:
#     print(args.square**2)