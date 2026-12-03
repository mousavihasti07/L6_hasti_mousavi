def multiplication_table(number):
    multi=[]
    for i in range(1,11):
        operation= number*i
        multi.append(operation)
    return multi

multiplication_number=multiplication_table(7)
print(multiplication_number)
#[7, 14, 21, 28, 35, 42, 49, 56, 63, 70]



