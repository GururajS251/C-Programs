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
