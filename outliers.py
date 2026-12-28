import numpy as np
import pandas as pd
arr = np.array(list(map(int,input("Enter the Elements of an Array: ").split())))
print("Array Elements: ")
print(arr)

q1 = np.percentile(arr,25)
q2 = np.percentile(arr,50)
q3 = np.percentile(arr,75)
print("Q1 = ",q1)
print("Q2 or Median = ",q2)
print("Q3 = ",q3)


iqr = q3 - q1

upperfence = q3 + (1.5 * iqr)
lowerfence = q1 - (1.5 * iqr)

l = []
for i in arr:
   if (i >= lowerfence) and (i <= upperfence):
      l.append(i)
print("New Array: ",l)