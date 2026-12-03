def reverse_count(start, end):
    reverse=[]
    for i in range(end,start-1,-1):
        reverse.append(i)
    return reverse

reverse_numbre= reverse_count(1,20)
print(reverse_numbre)
#[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
















