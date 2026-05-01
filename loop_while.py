# colours=["red","green","blue","yellow"]
# for i in colours:
#     print(i)
#     for colour in i:
#         print(colour)


# count=10
# while (count>0):
#     print(count)
#     count=count-1

# from sympy import*
# x,y=symbols('x y')
# u=exp(x)*(x*cos(y)-y*sin(y))
# dux=diff(u,x)
# duy=diff(u,y)
# duxy=diff(dux,y)
# duyx=diff(duy,x)
# if duxy==duyx:
#     print("mixed partial derivation are equal")
# else:
#     print("mixed partial derivation are not equal")

num_element=int(input("Enter the number of elements for your list: "))
my_list=[]
for i in range (num_element):
    element=int(input(f"Enter element{i+1}: "))
    my_list.append(element)
print(my_list)
# new_element=int(input("Enter new element to add: "))

# new_position=int(input("Enter which position you need to add: "))
# my_list.insert(new_position,new_element)
# print("After insertion:",my_list)
my_list_1=int(input("Which number want to be removed from the above list: "))
my_list.remove(my_list_1)
print("After removing your number: ",my_list)
my_list_2=int(input("Which number want to be added for the fruther up coming list: "))
my_list.append(my_list_2)
print("After appending your number: ",my_list)