import numpy as np
# # creating an array.

# # 1D array 
# num = np. array([1,2,3,4,5])
# print(num)
# #2D array
# num = np. array([[1,2,3],[4,5,6]])
# print(num)

# # Methods and operations in numpy python:
# num= np.array([[1,2,3],[4,5,6],[7,8,9]])
# # ndim():returns the no of dimensions of the array
# print(num.ndim)
# #shape():returns a tuple showing the size of the dimensions (rows,columns,etc...)
# print(num.shape)
# #size(): returns the total numbers of elements.
# print(num.size)
# #dtype():returns the data types of the elements in the array
# print(num.dtype)#int


# #creating array using numpy methods.
# #zero():creats an array of zeros based on type given number
# print(np.zeros(5))
# # ones(): creats an array of ones based on type given number
# print(np.ones(5))
# #arrange:creates an array from starting value to ending value with step number
# print(np.arange(1,9,1))
# # Linspace():creates numbers evenly spaced between 0 and 1
# print(np.linspace(0,1,4))

# mathamatecial operations:
arr = np.array([1,2,3,4,5])
print(arr+10)
print(arr*3)
print(arr**2)
print(arr/2)
print(arr//2)

# Aggregate Functions:
# sum ():
arr = np.array([1,2,3,4,5])
print(np.sum(arr))
#mean():
print(np.mean(arr))
#max():
print(np.max(arr))
#std():
print(np.std(arr))

# Multi-dimensional arrays (matrix operation):
mat1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
mat2 = np.array([[9,8,7],[6,5,4],[3,2,1]])
print(mat1+mat2)
print(mat1*mat2)
print(mat1**mat2)
# DOT ():
print(np.dot(mat1,mat2))
# TRANSPOSE():
print(np.transpose(mat1,mat2))
