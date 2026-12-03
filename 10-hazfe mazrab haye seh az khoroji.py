def skip_multiples_of_three(start, end):
    target=[]
    for i in range(start,end+1):
        if i%3 == 0:
            target.append(i)
            continue
    return target
        
zarf= skip_multiples_of_three(1,30)
print(zarf)
#[3, 6, 9, 12, 15, 18, 21, 24, 27, 30]

