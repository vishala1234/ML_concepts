import numpy as np

old_salary = np.array([25000, 30000, 35000, 40000, 50000])

new_salary = old_salary * 1.15

print("Old Salaries:", old_salary)
print("New Salaries:", new_salary)
print("Total Old Salary:", np.sum(old_salary))
print("Total New Salary:", np.sum(new_salary))
print("Average New Salary:", np.mean(new_salary))