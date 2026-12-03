def square_numbers(numbers):
    square_list=[]
    for i in numbers:
        square= i**2
        square_list.append(square)
    return square_list

zarf= square_numbers([10,8,6,4,2])
print(zarf)#[100, 64, 36, 16, 4]



