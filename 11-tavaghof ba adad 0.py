def sum_until_zero(max_count):
    total=0
    for i in range(0,max_count):
        number= float(input('enter number:'))
        if number ==0:
             break
        total += number
    return total
         
        
zarf = sum_until_zero(3)
print(zarf)





