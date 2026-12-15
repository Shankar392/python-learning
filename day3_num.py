import numpy as np 
marks = np.array([
    [70,80,90],
    [60,75,85],
    [88,92,79],
    [55,65,70],
])
print("marks")
print(marks)
print("Shape:",marks.shape)
print("Data type:",marks.dtype)
print("size:",marks.size)
print("Total marks;")
print(marks.sum(axis=1)) 