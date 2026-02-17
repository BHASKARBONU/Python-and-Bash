
# Grade checker Question No => 1

# def grade_check():
#     marks = int(input("Enter your marks: \n"))
    
#     if marks >= 90:
#         return "A"
#     elif marks >= 80 and marks <= 89:
#         return "B"
#     elif marks >= 70 and marks <= 79:
#         return "C"
#     elif marks >= 60 and marks <= 69:
#         return "D"
#     else:
#         return "F"
    
    
# grade = grade_check()
# print(f'Your grade is {grade}')



# dictionary
# students ={
#     'bhaskar': "B",
#     'tapan': "A",
#     'suraj': "C",
#     'ram': "D"
# }
    
# def add_update_students_grade ():
#     action = input("Enter your action (add/update/view): \n").strip().lower()

#     if action == 'view':
#         print("\nStudent Grades:")
#         for name, grade in students.items():
#             print(f'{name} : {grade}')
      
#     elif action == 'add':
#         name = input("Enter student name: \n").strip().lower()
#         mn=name.replace(' ', '_')
        
#         if mn in students:
#             print("Student already exists. Use update option.")
#         else:
#             grade = input("Enter student grade: \n").strip().upper()
#             students[mn] = grade
#             print("Student added successfully.")
#             print("Data is:", students) 

#     elif action == "update":
#         name = input("Enter student name: \n").strip().lower()
#         mn=name.replace(' ', '_')
        
#         if mn in students:
#             grade = input("Enter new grade: \n").strip().upper()
#             students[mn] = grade
#             print("Grade updated successfully.")
#             print("Data is:", students) 
#         else:
#             print("Student not found. Use add option.")
#     else:
#          print("Invalid action.")
    
# add_update_students_grade()


# def file_write():
#     text = input("Enter your text: \n")
    
#     file = open('data.txt', 'w')
#     file.write(text)
    
#     file.close()
    
# file_write()

# def read_file_and_display():
#     file=open('data.txt', 'r')
#     content = file.read()
#     print(content)
    
#     file.close()
    
# read_file_and_display()    
    
    
