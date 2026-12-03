def analyze_even_numbers(numbers):
    count=0
    even_list=[]
    for i in numbers:
        if i%2 == 0:
            count+=1
            even_list.append(i)
    return count,even_list

evens= analyze_even_numbers([1,15,16,18,335,6,4,8,66,19])
print(evens)
#(6, [16, 18, 6, 4, 8, 66])


