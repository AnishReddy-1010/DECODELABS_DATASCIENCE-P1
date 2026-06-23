import pandas as pd

data = pd.read_csv("../datasets/students.csv")

print(data.head())

print("\nRows and Columns:")
print(data.shape)

print("\nColumn Names:")
print(data.columns)