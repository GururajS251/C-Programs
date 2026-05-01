try:
    a=int(input("Enter the value for multiplcation: "))
    print(f"the multiplication of {a} is given belowe")
except Exception as e:
    print("make sure that your input should be a number{integer}")
    exit()
for i in range(1,11):
     print(f"{a} x {i} =",(a)*i)

    
print("the code as runed succesfully")
print("thank you for choosing me!!!!")