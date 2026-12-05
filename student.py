class Student:
    def __init__(self,name,student_id,department,grades):
        self.name=name
        self.student_id= student_id
        self.department= department
        self.grades= grades

    def show_info(self):
        print(self.name)
        print(self.student_id)
        print(self.department)
        print(self.grades)

    def add_grade(self,grade):
        self.grades.append(grade)
            
    def __str__(self):
        return f"Name: {self.name}\nStudent ID: {self.student_id}\nDepartment: {self.department}\nGrades: {self.grades}"


