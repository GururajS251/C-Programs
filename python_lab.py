#1a)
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


# 1b)senior citizen or not
import sys
from datetime import datetime

current = datetime.now()

name = input("Enter your name: ")
year = int(input("Enter your birth year: "))

if year >= current.year:
    print("Invalid year")
    sys.exit()

age = current.year - year

if age >= 60:
    print(name + " is a senior citizen")
else:
    print(name + " is not a senior citizen")


# 2a)fibonacci numbers
n = int(input("Enter N-length of Fibonacci sequence: "))

if n < 0:
    print("Invalid input")
elif n == 0:
    print("0")
else:
    a = 0
    b = 1
    print("The Fibonacci series is:")
    print(a)
    print(b)
    for i in range(2, n):
        c = b
        b = a + b
        a = c
        print(b)   


# 2b)list methods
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


#3a)find out mean,variance and standard deviation
import math

try:
    n=int(input("Enter the value of n: "))
    nums=[]
    print("Enter "+str(n)+" value: ")
except:
    print("invalived input try again")
    exit()
    for i in range(n):
        num=int(input())
        nums.append(num)
    sum_of_nums=0
    for x in nums:
        sum_of_nums+=x

    n=len(nums)
    mean=sum(nums)/n

    deviations=[]
    for x in nums:
        deviations.append((x-mean)**2)
        
    variance=sum(deviations)/n
    std_dev=math.sqrt(variance)
    std_dev=round(std_dev,4)
    print("mean of the given data is: ",str(mean))
    print("Variance of the given data is: ",str(variance))
    print("Standard deviation of given data is: ",str(std_dev))


#3b)frequency
number=input("Enter the values: ")
freq_dict={}
for digit in number:
    if digit not in freq_dict:
        freq_dict[digit]=1
    else:
        freq_dict[digit]+=1
for key in sorted(freq_dict.keys()):
    print("\n Frequency of digit "+key+" in the given number is: ",str(freq_dict[key]))


#4)frequently appearing words in text file
file=open("words.txt ","r")
freq_dict={}
for line in file.readlines():
    for word in line.split():
        if word not in freq_dict:
            freq_dict[word]=1
        else:
            freq_dict[word]+=1
file.close()
freq_words=sorted(freq_dict.items(),key=lambda x:x[1],reverse=True)[:10]
print("top 10 most occuring words in given file are\n")
for x in freq_words:
    print("words: "+x[0]+" with occurance: "+str(x[1]))

#6)
read_file=open("word.txt","r")
words=[]
for line in read_file.readlines():
    temp=line.split()
    for word in temp:
        word=word.strip()#remove extra space or new lines
        word=word.strip("\n")#remove newline characters
        words.append(word)#adds the cleaned word into the word list
        
read_file.close()
print(len(words))
words.sort()
print(words)
sorted_file=open("sorted_word.txt","w")
for word in words:
    sorted_file.writelines(word) 
    sorted_file.writelines('\n')
   
sorted_file.close()
 
#7)
def DivExp(a,b):
    try:
        c=a/b
        print(c)
    except ZeroDivisionError:
        print("Error: Denominator cannot be zero")
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
DivExp(num1,num2)

#8)
class Complex:
    def _init_(self):
        self.real_part = 0
        self.img_part = 0

    def display(self):
        print(str(self.real_part) + "+" + str(self.img_part) + "i")


def add_complex(c1, c2):
    c3 = Complex()
    c3.real_part = c1.real_part + c2.real_part
    c3.img_part = c1.img_part + c2.img_part
    return c3


n = int(input("Enter the number of complex numbers you want to add (>=2): "))

complex_nums = []
for i in range(n):
    complex_num = Complex()
    print("Complex Number = " + str(i+1) + ":")
    complex_num.real_part = int(input("Enter real part:"))
    complex_num.img_part = int(input("Enter imaginary part:"))
    print("Entered complex number is:", end="")
    complex_num.display()
    complex_nums.append(complex_num)

complex_sum = add_complex(complex_nums[0], complex_nums[1])
for i in range(2, n):
    complex_sum = add_complex(complex_sum, complex_nums[i])

print("\n")
print("Sum of all the complex number is:", end="")
complex_sum.display()
