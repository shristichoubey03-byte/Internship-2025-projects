import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load Excel file
df = pd.read_excel(r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project(Germany).xlsx")
df = df.dropna(subset=['YEAR', 'TOTAL PC/LAPTOP SHIPMENTS(Millions)'])
df['YEAR'] = pd.to_numeric(df['YEAR'], errors='coerce')  # Ensure year is numeric # Ensure the file is in your working directory

# Prepare data
X = df[['YEAR']]
y = df['TOTAL PC/LAPTOP SHIPMENTS(Millions)']

# Train linear regression model
model = LinearRegression()
model.fit(X, y)

# Predict sales for the next 5 years
future_years = np.array([[2024], [2025], [2026], [2027], [2028]])
predicted_sales = model.predict(future_years)

# Display results
for year, sales in zip(future_years.flatten(), predicted_sales):
    print(f"Predicted Sales for {year}: {sales:.2f}")

# Plot
plt.scatter(X, y, color='blue', label='Actual Sales')
plt.plot(X, model.predict(X), color='green', label='Trend Line')
plt.plot(future_years, predicted_sales, color='red', linestyle='--', label='Forecast')
plt.xlabel('YEAR')
plt.ylabel('TOTAL PC/LAPTOP SHIPMENTS(Millions)')
plt.title('Laptop Sales Forecast')
plt.legend()
plt.grid(True)
plt.show()
