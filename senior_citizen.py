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

    