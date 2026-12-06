import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load Excel file
df = pd.read_excel(r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project(Germany).xlsx")
df = df.dropna(subset=['YEAR', 'TOTAL PC/LAPTOP SHIPMENTS(Millions)'])
df['YEAR'] = pd.to_numeric(df['YEAR'], errors='coerce')  # Ensure year is numeric

# Prepare data
X = df[['YEAR']]
y = df['TOTAL PC/LAPTOP SHIPMENTS(Millions)']

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict future sales
future_years = np.array([[2024], [2025], [2026], [2027], [2028]])
predicted_sales = model.predict(future_years)

#Bar plot
plt.figure(figsize=(10, 6))
plt.bar(future_years.flatten(), predicted_sales, color='skyblue', edgecolor='black')

# Add labels and title
plt.xlabel('YEAR')
plt.ylabel('TOTAL PC/LAPTOP SHIPMENTS(Millions)')
plt.title('Forecasted PC/Laptop Shipments in the UK (2024-2028)')
plt.xticks(future_years.flatten())  # Ensure all years are shown on x-axis
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Annotate each bar with the value
for x, y_val in zip(future_years.flatten(), predicted_sales):
    plt.text(x, y_val + 0.5, f'{y_val:.1f}', ha='center', va='bottom', fontsize=9)

# Show plot
plt.tight_layout()
plt.show()
