# Advanced EDA and Feature Engineering Project

## Project Overview

This project was completed as part of the DecodeLabs Data Science Internship.

The objective of this project is to perform Exploratory Data Analysis (EDA), handle missing values, detect outliers, and create new features to improve data quality and prepare the dataset for future machine learning applications.

---

## Dataset Information

The dataset contains e-commerce order information with the following attributes:

* OrderID
* Date
* CustomerID
* Product
* Quantity
* UnitPrice
* ShippingAddress
* PaymentMethod
* OrderStatus
* TrackingNumber
* ItemsInCart
* CouponCode
* ReferralSource
* TotalPrice

### Dataset Size

* Rows: 1200
* Columns: 14

---

## Missing Value Handling

The dataset was analyzed for missing values using:

```python
df.isnull().sum()
```

### Findings

* CouponCode contained 309 missing values.
* All other columns had no missing values.

### Solution

Missing CouponCode values were replaced with:

```python
df["CouponCode"] = df["CouponCode"].fillna("NO_COUPON")
```

This ensured that the dataset contained no null values.

---

## Feature Engineering

Three new features were created:

### 1. AverageItemValue

Represents the average value of each item in an order.

```python
df["AverageItemValue"] = df["TotalPrice"] / df["Quantity"]
```

### 2. HasCoupon

Indicates whether a coupon was used.

```python
df["HasCoupon"] = df["CouponCode"].apply(
    lambda x: 0 if x == "NO_COUPON" else 1
)
```

### 3. HighValueOrder

Identifies orders with a total value greater than 1000.

```python
df["HighValueOrder"] = df["TotalPrice"].apply(
    lambda x: 1 if x > 1000 else 0
)
```

---

## Outlier Detection

Outliers were detected using the Interquartile Range (IQR) method.

### Formula

```python
Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1
```

Outliers were identified using:

```python
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
```

### Results

* Q1 = 410.52
* Q3 = 1578.475
* IQR = 1167.955
* Outliers Detected = 8

---

## Exploratory Data Analysis (EDA)

The following visualizations were generated:

1. Product Distribution
2. Order Status Distribution
3. Total Price Distribution

These visualizations helped understand product popularity, order trends, and pricing behavior.

---

## Output

The processed dataset was saved as:

```text
outputs/project1_processed.csv
```

The final dataset contains:

* Cleaned data
* No missing values
* Engineered features
* Outlier analysis results

---

## Technologies Used

* Python
* Pandas
* Matplotlib
* VS Code

---

## Conclusion

This project successfully performed data cleaning, feature engineering, outlier detection, and exploratory data analysis on an e-commerce dataset. The processed dataset is now ready for advanced analytics and machine learning applications.
