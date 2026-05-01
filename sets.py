# s1={1,2,5,6}
# s2={3,6,7}
# print(s1.union(s2)) # it gives all the eliment leaveing common eliment
# print(s1.intersection(s2)) # it gives only the common eliment
# s1.update(s2)
# print(s1,s2)


# cities={"tokyo","madrid","berlin","delhi"}
# cities2={"seoul","kabul","delhi"}
# cities3=cities.difference_update(cities2) # (A-B)
# print(cities3)


# cities={"tokyo","madrid","berlin","delhi"}
# cities2={"tokyo","seoul","kabul","delhi"}
# cities3=cities.symmetric_difference(cities2) #(A union B)-(A intersection B) 
# print(cities3)


# cities={"tokyo","madrid","berlin","delhi"}
# cities2={"tokyo","seoul","kabul","delhi"}
# print(cities.isdisjoint(cities2)) #in this set there should be no common eliment on both the side


# cities={"tokyo","madrid","berlin","delhi"}
# cities2={"seoul","kabul",}
# print(cities.issuperset(cities2)) # it means the second eliment of the set should be existed in first eliments of sets


cities={"tokyo","madrid","berlin","delhi"}
cities2={"tokyo","berlin",}
print(cities2.issubset(cities)) # it means the first eliment of set as the second eliment of set