class Classes:
    def __init__(self, class_name, teacher, schedule):
        self.class_name = class_name
        self.teacher = teacher
        self.schedule = schedule

    def show_class(self):
        print(f"Class: {self.class_name} | Teacher: {self.teacher} | Time: {self.schedule}")