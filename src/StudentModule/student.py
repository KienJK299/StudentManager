class Student:
    def __init__(self, student_id, name, email):
        self.id = student_id
        self.name = name
        self.email = email

    def show_info(self):
        print(f"Student: {self.id} - {self.name} - {self.email}")