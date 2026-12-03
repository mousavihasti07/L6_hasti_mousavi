
student= [("Ali", 22),("Sara", 19),("Reza", 25),("Nima", 20),("Mina", 23)]

def format_students(students):
    student_list=[]
    for name,age in students:
        student_list.append(f'name:{name} , age:{age}')
    return student_list
        
zarf = format_students(student)
print(zarf)
