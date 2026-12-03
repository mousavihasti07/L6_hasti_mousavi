student = [("Ali", 18),("Sara", 12),("Reza", 9),("Mina", 20),("Nima", 14)]

def filter_students_by_grade(students, min_grade):
    target_student =[]
    for name,score in students:
        if score>= min_grade:
            target_student.append(name)
    return target_student
        
zarf = filter_students_by_grade(student,15)
print(zarf)#['Ali', 'Mina']
            



