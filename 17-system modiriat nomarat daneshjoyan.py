
student = [
("Ali", 22, 18),
("Sara", 20, 15),
("Reza", 23, 9),
("Mina", 21, 20),
("Nima", 19, 12),
("Amir", 24, 7)
]

def analyze_students(students):
    student_list=[]
    total_score= 0
    rejected_list= []
    high_score= students[0][2]
    
    for name,age,score in students:
        student_list.append(f'name:{name},age:{age},score:{score}')
        total_score += score
        
        if score < 10:
            rejected_list.append(name)
           
        if score > high_score:
            high_score = score
            top_score = name
    
    average = total_score/len(students)
    above_average_list=[]
    for name,age,score in students:
        if score > average:
            above_average_list.append(name)        
    
    return student_list,rejected_list,top_score,above_average_list
            
print(analyze_students(student))
#(['name:Ali,age:22,score:18', 'name:Sara,age:20,score:15', 'name:Reza,age:23,score:9', 'name:Mina,age:21,score:20', 'name:Nima,age:19,score:12', 'name:Amir,age:24,score:7'], ['Reza', 'Amir'], 'Mina', ['Ali', 'Sara', 'Mina'])



