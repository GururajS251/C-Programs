countries=("india","uk","italy","spain")
temp=list(countries)
temp.append("russia")
temp.pop(3)
temp[2]="finland"
countries=tuple(temp)
print(countries)


names1=("guru","varun",)
names2=("shivaram","jyothi")
family=names2+names1
print(family)

num=(0,1,2,3,2,31,1,3,2,3)
res=num.index(3,4,8)
print("number of 3\'s in num: ",res)