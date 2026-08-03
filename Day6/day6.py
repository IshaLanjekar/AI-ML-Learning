import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("mobile_sales.csv")

print(df)

# Scatter Plot
plt.figure(figsize=(6,4))
plt.scatter(df["Brand"], df["UnitsSold"])
plt.title("Mobile Sales - Scatter Plot")
plt.xlabel("Brand")
plt.ylabel("Units Sold")
plt.show()

# Bar Chart
plt.figure(figsize=(6,4))
plt.bar(df["Brand"], df["UnitsSold"])
plt.title("Mobile Sales - Bar Chart")
plt.xlabel("Brand")
plt.ylabel("Units Sold")
plt.show()

# Line Chart
plt.figure(figsize=(6,4))
plt.plot(df["Brand"], df["UnitsSold"], marker="o")
plt.title("Mobile Sales - Line Chart")
plt.xlabel("Brand")
plt.ylabel("Units Sold")
plt.show()