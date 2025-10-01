a_list = []
for i in range(0,2):
    b = input("enter any value")
    a_list.append(b)
with open("new.txt",'w') as file:
    for item in a_list:
        file.write(item)