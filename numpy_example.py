import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print("Array:", numbers)
print("Array A:", a)
print("Array B:", b)

print("Addition:", np.add(a, b))
print("Subtraction:", np.subtract(a, b))
print("Multiplication:", np.multiply(a, b))
print("Division:", np.divide(a, b))

print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
print("Standard Deviation:", np.std(numbers))