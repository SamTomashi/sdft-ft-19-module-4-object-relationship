# class TM:
#     def __init__(self, name):
#         self.name = name

#     @property
#     def students(self):
#         # return [student for student in Student.all_students if student.tm == self]

#         all_students = []
#         for student in Student.all_students:
#             if student.tm == self:
#                 all_students.append(student)
#         return all_students
       

#     def assign_student(self, student):
#         student.tm = self


# class Student:

#     all_students = []

#     def __init__(self, name, year_of_birth):
#         self.name = name
#         self.year_of_birth = year_of_birth
#         self._tm = None
#         Student.all_students.append(self)

#     @property
#     def tm(self):
#         return self._tm

#     @tm.setter
#     def tm(self, value):
#         self._tm = value

# tomashi = TM("Tomashi")
# andrew = Student("Andrew", 1999)
# saint = Student("Saint", 2000)
# tomashi.assign_student(andrew)
# tomashi.assign_student(saint)

# print(saint.tm.name)
# print(andrew.tm.name)

# print(tomashi.students)


# '''
# TM 1 ----> * Student
# '''
from datetime import datetime
class Student:
    def __init__(self, name):
        self.name = name
        self.enrollments = []
        # self.courses = []

    def enrol(self, course):
        self.courses.append(course)
        course.add_student(self)

class Course:
    def __init__(self, name):
        self.name = name
        self.enrollments = []
        # self.students = []

    def add_student(self, student):
        self.students.append(student)

class Enrollment:
    def __init__(self, student, course):
        self.student = student
        self.course = course
        self.date = datetime.now()


db_design = Course("Database design")
english = Course("English")

abigael = Student("Abigael")
chloe = Student("Chloe")

db_enrollment = Enrollment(abigael, db_design)
abigael.enrollments.append(db_enrollment)

print(abigael.enrollments)







