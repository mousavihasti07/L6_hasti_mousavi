def find_number(numbers, target):
    for i in numbers:
        if target in numbers:
             print('number found.')
             return True
            
        else:
            print('number not found.')
            return False


zarf= find_number([1,22,44,46],2) #number not found.
