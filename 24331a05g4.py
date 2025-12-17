import numpy as np

#regular array
arr = np.array([[1, 2], [3, 4]])
print("Regular array:")
print(arr)
print("shape of Array: ",arr.shape)

#matrix using asmatrix()
matrix = np.asmatrix(arr)
print("Matrix created with asmatrix()):")
print(matrix)
print("shape of Matrix: ",matrix.shape)
#key difference between regular array and matrix with asmatrix()
print("Multiplication Difference")
#Arrays
a = np.array([[1, 2], [3, 4]])
b = np.array([[2, 0], [1, 2]])
print("Arrays a and b:")
print("a=",a)
print("b=",b)
print("Array multiplication (element wise):")
print(a * b)  

a_mat = np.asmatrix(a)
b_mat = np.asmatrix(b)
print("Matrix multiplication:")
print(a_mat * b_mat) 

print("\nModern way of multiplication with @ operator:")
print(a @ b)