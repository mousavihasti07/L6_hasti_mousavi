
def odd_list(start,end):
    odd=[]
    for i in range(start,end+1):
        if i%2 != 0:
            odd.append(i)
    return odd 

odd_number=odd_list(1,50)
print(odd_number) #[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49]
















