user = [
(1, "ali", "active"),
(2, "sara", "inactive"),
(3, "reza", "active"),
(4, "mina", "inactive"),
(5, "nima", "active")
]

def search_user(users, username):
    name_list=[]
    for ID,name,status in users:
        name_list.append(name)
        if username in name_list:
            return ID,status
    else:
        return None
    
a = search_user(user,'ali')
print(a)#(1, 'active')
