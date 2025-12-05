class Grade:
    def __init__(self, student_id, course_id, score):
        self.student_id = student_id
        self.course_id = course_id
        self.score = score

    def show_grade(self):
        print(f"Grade | Student: {self.student_id} | Course: {self.course_id} | Score: {self.score}")