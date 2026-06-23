import pandas as pd

data = pd.DataFrame({
    "Marks": [10, 12, 11, 13, 15, 1000]
})

Q1 = data["Marks"].quantile(0.25)
Q3 = data["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = data[
    (data["Marks"] < lower) |
    (data["Marks"] > upper)
]

print("Outliers:")
print(outliers)