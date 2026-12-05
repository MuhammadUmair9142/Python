import numpy as np 

# array=np.array([
#     [1,2,3,4,5],
#     [6,5,4,3,2],
#     [2,4,6,7,8],
#     [9,1,4,2,3]
#     ])

# print 2nd step:
# print(array[1:4:2])

# same as before:
# print(array[::3])

# reverse the startting point
# print(array[::-2])

# give the 1 dimention 3rd index of all indexes:
# print(array[:,3])


# Scalar Arithmatic:

# new_list = np.array([1,2,3,4,5])

# print(new_list + 2)
# print(new_list - 2)
# print(new_list * 2)
# print(new_list / 2)
# print(new_list ** 2)


# print(np.sqrt(new_list))
# print(np.mean(new_list))


# find the area of circle by using radii/radius

# radius = np.array([20,45,40,30,30])

# area = 3.142 * radius ** 2

# print(area)


import matplotlib.pyplot as plt

time = np.linspace(0,1,500)
# print(time)
signal = np.sin(2*np.pi*5*time)
# print(signal)

signal[225] += 0.5
plt.plot(time,signal)
plt.show()

difference = np.diff(signal)
abnormal = np.where(difference > 0.5)
print(f"Abnormal Spike: {abnormal}")

