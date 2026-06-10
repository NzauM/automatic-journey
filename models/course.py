import json
class Course:
    all_courses = []
    FILE_PATH = 'data/courses.json'
    def __init__(self,name,duration,fees):
        self.name = name
        self.duration = duration
        self.fees = fees
        Course.all_courses.append(self)
        pass

    def __repr__(self):
        return f'Course:  {self.name}'
        pass

    def save_to_json(self):
        try:
            with open(self.FILE_PATH,'r') as f:
                existing_data = json.load(f)
            existing_data.append(self.__dict__)
            with open(self.FILE_PATH,'w') as f:
                json.dump(existing_data,f)
            print(f'{self} successfully saved')
        except Exception as e:
            print(f'An error occured: {e}')

    @classmethod
    def read_all(cls):
        with open(cls.FILE_PATH,'r') as f:
            data = json.load(f)
        print(data)

        all_courses = [Course(**course_info) for course_info in data]
        return all_courses
    
    def read_one(self,record_id):
        course_inst = None
        with open(self.FILE_PATH,'r') as f:
            data = json.load(f)

        for course in data:
            if course.get('id') == record_id:
                course_inst = Course(**course)
                print(f'{course_inst} found:')
                break
        if course_inst:
            print(f'Course Found, Details: {course_inst}')
        else:
            print('Course not found')
        


            

    pass

# ci = Course("DS2","3 weeks",3000)
