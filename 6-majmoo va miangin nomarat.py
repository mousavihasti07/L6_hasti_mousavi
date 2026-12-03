def calculate_scores(scores):
    total=0
    for i in scores:
        total+=i
    average= total/len(scores)
    return total,average

calculated_scores= calculate_scores([19 ,14 ,16 ,20 ,12 ,18,15])
print(calculated_scores)#(114, 16.285714285714285)

