from src.StudentModule.student import Student
from src.ClassModule.classes import Classes
from src.CourseModule.course import Course
from src.GradeModule.grade import Grade

def main():
    # Student
    s1 = Student("SV001", "Ngô Thanh Kiên", "kien@example.com")
    s2 = Student("SV002", "ABC", "abc@gmail.com")
    s1.show_info()
    s2.show_info()

    # Class
    c1 = Classes("CTK44", "Thầy Nam", "Mon-Wed 7:30")
    c1.show_class()

    # Course
    course1 = Course("CSE101", "Lập trình Python", 3)
    course1.show_course()

    # Grade
    g1 = Grade("SV001", "CSE101", 9.0)
    g1.show_grade()

if __name__ == "__main__":
    main()
