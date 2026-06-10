import json

class Student:
    all_students = []
    def __init__(self,id,name,email):
        self.name = name
        self.email = email
        self.id = id
        Student.all_students.append(self)
        self.save_to_json()

    def __repr__(self):
        return f'Student: {self.name}'
        pass

    def save_to_json(self):
        filepath = 'data/students.json'
        with open(filepath,'r') as f:
            db = json.load(f)
        db[self.id] = {"id":self.id,"name":self.name,"email":self.email}

        with open(filepath,"w") as f:
            json.dump(db,f,indent=4)

        pass

    @classmethod
    def read_from_json(cls):
        filepath = 'data/students.json'
        with open(filepath,"r") as f:
            db = json.load(f)
        student_list = []
        for student in db.values():
            student_list.append(cls(student["name"],student["email"],student["id"]))
        return student_list