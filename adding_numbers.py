num_1=int(input("Enter the first number: "))
num_2=int(input("Enter the second number: "))
choice=int(input("Enter your choice:1-Add,2-substract,3-Multiply,4-Division: "))
if (choice==1):
    print("Addition of two numbers is:",num_1+num_2)
elif (choice==2):
    print("Substraction of two numbers is:",num_1-num_2)
elif (choice==3):
    print("Multiplication of two number is:",num_1*num_2)
elif (choice==4):
     print("division of two numbers is:",num_1/num_2)
else:
    (choice>4)
    print("invalide choice")