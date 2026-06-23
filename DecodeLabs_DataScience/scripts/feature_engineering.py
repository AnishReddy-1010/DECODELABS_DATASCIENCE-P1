import pandas as pd

data = pd.DataFrame({
    "Quantity": [2, 3, 5],
    "UnitPrice": [500, 200, 100]
})

data["TotalPrice"] = data["Quantity"] * data["UnitPrice"]

print(data)