from copy import deepcopy

# Original Dictionary
d1 = {'name': 'Guru Raj', 'age': 18, 'marks': [90, 85, 88]}

# Copy using assignment
d_assign = d1

# Copy using shallow copy
d_shallow = d1.copy()

# Copy using deep copy
d_deep = deepcopy(d1)
a=32
b=43
c=63
# Modify copies
d_assign['age'] = 20
d_shallow['name'] = "GRS"
d_shallow['marks'][0] = 50  # nested list change
d_deep['marks'][1] = 30

# Output Results
print("Original Dictionary:", d1)
print("Assignment Copy:", d_assign)
print("Shallow Copy:", d_shallow)
print("Deep Copy:", d_deep)