# import math
# n=int(input("Enter the values of n:"))
# num=[]
# print("Enter"+str(n)+"values:")
# for i in range(n):
#     num=int(input())
#     nums.append(num)

# sum_of_nums=0
# for x in nums:
#     sum_of_nums+=x

# n=len(nums)
# mean=sum(nums)/n

# deviations=[]
# for x in nums:
#     deviations.append((x-mean)**2)

# varince=sum(deviationd=s)
# std_dev=math.sqrt(varince)
# std_dev=round(std_dev,4)
# print("mean of given data is:"+str(mean))
# print("Variance of given data is:"+str(varince))
# print("Standard deviation of given data is:"+str(std_dev))
import math

try:
    n = int(input("Enter the number of values (n): "))
except ValueError:
    print("Invalid input: please enter an integer for n.")
    raise SystemExit

if n <= 0:
    print("n must be a positive integer.")
    raise SystemExit

nums = []
print(f"Enter {n} values (one per line):")
for i in range(n):
    try:
        value = float(input())
    except ValueError:
        print("Invalid input: please enter numeric values.")
        raise SystemExit
    nums.append(value)

mean = sum(nums) / n

deviations = [(x - mean) ** 2 for x in nums]
variance = sum(deviations) / n       # population variance
# If you want sample variance (divide by n-1), use: sum(deviations) / (n-1) when n>1

std_dev = math.sqrt(variance)
std_dev = round(std_dev, 4)

print("Mean of given data is: " + str(mean))
print("Variance of given data is: " + str(variance))
print("Standard deviation of given data is: " + str(std_dev))
