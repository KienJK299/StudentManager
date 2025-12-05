class Course:
    def __init__(self, course_id, course_name, credits):
        self.course_id = course_id
        self.course_name = course_name
        self.credits = credits

    def show_course(self):
        print(f"Course: {self.course_id} - {self.course_name} | {self.credits} credits")
