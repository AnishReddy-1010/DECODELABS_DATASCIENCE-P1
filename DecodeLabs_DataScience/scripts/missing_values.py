import pandas as pd

data = pd.read_csv("../datasets/students.csv")

data["Age"] = data["Age"].fillna(data["Age"].mean())

data["Marks"] = data["Marks"].fillna(data["Marks"].mean())

print(data)