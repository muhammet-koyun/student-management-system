from student import Student
import utils

students= []

while True:
     print("\n--- STUDENT MANAGEMENT SYSTEM ---")
     print("1. Add Student")
     print("2. Show Students")
     print("3. Find Student")
     print("4. Update Student")
     print("5. Remove Student")
     print("6. Exit")

     choice = input("Choose an option: ")
     
     if choice == "1":
          name = input("Student name: ")
          while True:
               student_id = input("Student ID: ")
               if ( 
                     len(student_id) == 7
                     and student_id.isdigit()
                     and not utils.student_id_exists(students, student_id)
               
               ):
                break
               print("Please enter a valid, unused 7-digit ID.")
          department= input("department:") 
          
          grades= []
          while True:
               try:
                    how_grade = int(input("How many grades: ?"))
                    if how_grade >= 0:
                         break
                    else:
                         print("Mistake Dont Negative number!")
               except ValueError:
                    print("Please enter a number.")
          for i in range(how_grade):
               while True:
                    try:
                         grade = int(input("grade=?"))
                         if  grade >=0 and grade <101:
                              break
                         else:
                              print("Please selecet (100-0)")
                    except ValueError:
                         print("Please select a number ")
               grades.append(grade)
          student = Student(name,student_id,department,grades)
          utils.add_student(students,student)

     elif choice == "2":
          for st in students:
                print(st, "\n")

     elif choice == "3":
          student_id = input("Student ID: ")
          student = utils.find_student_id(students,student_id)
          print(student)

     elif choice == "4":
          student_id = input("Student_ID: ")
          update_choice = input("""
          1.Name
          2.Department
          3.Grades
          
          Choose what to update:""")
          if update_choice == "1":
               new_name = input("New name: ")
               result=utils.update_student(students,student_id,update_choice,new_name)
               print(result)
          elif update_choice == "2":
               new_department = input("New department: ")
               result=utils.update_student(students,student_id,update_choice,new_department)
               print(result)
          elif update_choice == "3":
               new_grades = []
               while True:
                    try:

                        how_grade = int(input("How many grades? "))
                        if how_grade >= 0:
                         break
                        else:
                         print("Please enter zero or a positive number.")
                    except ValueError:
                         print("Please enter a number.")
               for i in range(how_grade):
                    while True:
                         try:
                              grade= int(input("New grade: "))
                              if grade >=0 and grade <=100:
                                   break
                              else:
                                   print("Please enter a grade between 0 and 100.")                    
                              new_grades.append(grade)
                         except ValueError:
                              print(" Please enter a number.")
                    new_grades.append(grade)
               result=utils.update_student(students,student_id,update_choice,new_grades)
               print(result)
     
     elif choice == "5":
          student_id = input("Student_ID: ")
          result= utils.remove_student(students,student_id)
          print(result)

     elif choice == "6":
          break
