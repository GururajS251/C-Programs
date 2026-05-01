#1
def calculateGmeane(a,b):
     mean=(a*b)/(a+b)
     print(mean)

a=int(input("Enter the value for a: "))
b=int(input("Enter the value for b: "))
def isGreater(a,b):
    if (a>b):
        print("\"First number is greater\"")
    elif (a==b):
        print("\"both the numbers are equale\"")
    else:
     print("\"Second number is greater\"8")
isGreater(a,b)
calculateGmeane(a,b)
c=int(input("Enter the value for c: "))
d=int(input("Enter the value for d: "))
isGreater(c,d)
calculateGmeane(c,d)

#2
def average(*numbers):
    sum=0
    for i in numbers:
        sum =sum+i
    print("Average is: ",sum/len(numbers)) 
average(4,5,6)   

#3
def name(fname="gururaj",Mname="",Lname=".S"):
    print("hello",fname,Mname,Lname)

name(Mname="shivaram")