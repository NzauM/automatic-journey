class Enrollment:
    def __init__(self,student,course):
        self.student = student
        self.course  = course
        self.grade = 0
        self.interaction = 0
        pass

    def __repr__(self):
        return f'Enrollment for {self.student.name} for {self.course.name}'