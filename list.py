my_list=[10,20,30,40]
my_list.insert(4,50)
print("After insertion:",my_list)
my_list.remove(30)
print("After removing:",my_list)
my_list.append(50)
print("After appending:",my_list)
print("length of the list:",len(my_list))
my_list.pop()
print("After poping:",my_list)
m=[60,70,80]
my_list.extend(m)
print("After the extention: ",my_list)
my_list.clear()
print(my_list)


# list=[j*j for j in range(4)]
# print(list)
# list=[j*j for j in range(10) if j%2==0]
# print(list)


# l=[11,33,22,44]
# print(l)
# m=l
# m[0]=0
# print(l)