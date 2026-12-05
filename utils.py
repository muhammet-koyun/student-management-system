def calculate_average(grades):
    if not grades:
        return 0

    return sum(grades) / len(grades)
    
def find_student_id(students,student_id):
    for st in students:
        if st.student_id == student_id:
            return st
    return  "not available"

def remove_student(students,student_id):
    for st in students:
        if st.student_id == student_id:
            students.remove(st)
            return "student deleted"
    return "not available"

def update_student(students, student_id, update_choice, new_value):
    for st in students:
        if st.student_id==student_id:
            if update_choice == "1":
                st.name= new_value
            elif update_choice == "2":
                st.department= new_value
            elif update_choice == "3":
                st.grades = new_value
            
            return "Student updated"
    return "not available"  

def add_student(students,student):
    students.append(student)

def student_id_exists(students,student_id):
    for st in students:
        if st.student_id == student_id:
            return True
        return False