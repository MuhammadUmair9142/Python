import numpy as np


# a = [1,2,3,4,5]
# b = [6,7,8,9,10]

# results = a + b

# print(results)


# c = np.array([1,2,3,4,5])
# d = np.array([6,7,8,9,10])

# results = a + b
# print(results)

# # list of zeros
# f = np.zeros(10)
# print(f)

# #list of ones
# g = np.ones(10)
# print(g)

# #linspace
# calculation = np.linspace(0,1,100)
# print(calculation)


c = np.array([
    [['a','b','c'],['d','e','f'],['g','h','i']],
    [['j','k','l'],['m','n','o'],['p','q','r']],
    [['s','t','u'],['v','w','x'],['y','z','a']]
])

print('c -->', c.ndim)

first_name =c[1,1,0] +c[2,0,2] + c[0,2,1] + c[0,0,0]+ c[1,1,0] + c[1,1,0] + c[0,0,0] + c[0,1,0]
last_name = c[2,0,2] + c[1,1,0] + c[0,0,0] + c[0,2,2] + c[1,2,2]
print (f"{first_name} {last_name}")