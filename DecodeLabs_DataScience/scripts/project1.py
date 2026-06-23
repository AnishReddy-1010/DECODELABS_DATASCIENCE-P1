import pandas as pd

df = pd.read_excel("../datasets/Dataset for Data Analytics.xlsx")

print("Dataset Loaded Successfully!")

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing coupon codes

df["CouponCode"] = df["CouponCode"].fillna("NO_COUPON")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Feature 1: Average value per item
df["AverageItemValue"] = df["TotalPrice"] / df["Quantity"]

# Feature 2: Whether coupon was used
df["HasCoupon"] = df["CouponCode"].apply(
    lambda x: 0 if x == "NO_COUPON" else 1
)

# Feature 3: High value order
df["HighValueOrder"] = df["TotalPrice"].apply(
    lambda x: 1 if x > 1000 else 0
)

print("\nNew Features Created Successfully!")

print(df[[
    "AverageItemValue",
    "HasCoupon",
    "HighValueOrder"
]].head())

# Outlier Detection using IQR

Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (df["TotalPrice"] < lower_bound)
    | (df["TotalPrice"] > upper_bound)
]

print("\nIQR Analysis")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("\nNumber of Outliers:")
print(len(outliers))

df.to_csv(
    "../outputs/project1_processed.csv",
    index=False
)

print("\nProcessed dataset saved successfully!")
import matplotlib.pyplot as plt

# Product Distribution
plt.figure(figsize=(8,5))
df["Product"].value_counts().plot(kind="bar")
plt.title("Product Distribution")
plt.xlabel("Product")
plt.ylabel("Count")
plt.show()

# Order Status Distribution
plt.figure(figsize=(8,5))
df["OrderStatus"].value_counts().plot(kind="bar")
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Count")
plt.show()

# Total Price Histogram
plt.figure(figsize=(8,5))
df["TotalPrice"].hist(bins=20)
plt.title("Total Price Distribution")
plt.xlabel("Total Price")
plt.ylabel("Frequency")
plt.show()