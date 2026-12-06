import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import seaborn as sns

# Use Seaborn style for better visuals
sns.set_theme(style="whitegrid")

# File paths mapped to countries
files = {
    "India": r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project.xlsx",
    "USA": r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project(USA).xlsx",
    "UK": r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project(UK).xlsx",
    "Germany": r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project(Germany).xlsx",
    "Canada": r"C:\Users\SHRISTI CHOUBEY\OneDrive\Desktop\pc shipment record_project(Canada).xlsx"
}

# Correct future years as NumPy array
future_years = np.array([[2024], [2025], [2026], [2027], [2028]])

# Dictionary to hold predictions
country_predictions = {}

# Process each country's data
for country, path in files.items():
    print(f"Processing {country} from {path}")
    
    # Read the Excel file
    df = pd.read_excel(path)

    # Ensure columns are named correctly
    df = df.rename(columns=lambda x: x.strip())
    
    # Handle any column name mismatches
    if 'YEAR' not in df.columns or 'TOTAL PC/LAPTOP SHIPMENTS(Millions)' not in df.columns:
        print(f"Skipping {country} due to missing columns.")
        continue

    # Clean and prepare data
    df = df.dropna(subset=['YEAR', 'TOTAL PC/LAPTOP SHIPMENTS(Millions)'])
    df['YEAR'] = pd.to_numeric(df['YEAR'], errors='coerce')
    X = df[['YEAR']]
    y = df['TOTAL PC/LAPTOP SHIPMENTS(Millions)']

    # Train linear regression model
    model = LinearRegression()
    model.fit(X, y)

    # Predict future shipments
    predicted_sales = model.predict(future_years)
    country_predictions[country] = predicted_sales

# Convert predictions to DataFrame
pred_df = pd.DataFrame(country_predictions, index=future_years.flatten())
pred_df.index.name = 'Year'

# Plotting the combined bar chart
plt.figure(figsize=(12, 7))
pred_df.plot(kind='bar', colormap='viridis', edgecolor='black')

# Add chart labels and style
plt.title('Predicted PC/Laptop Shipments (2024–2028) by Country', fontsize=16, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Predicted Shipments (Millions)', fontsize=12)
plt.xticks(rotation=0, fontsize=10)
plt.yticks(fontsize=10)
plt.legend(title='Country', fontsize=10, title_fontsize=11)
plt.tight_layout()
plt.box(False)

# Show plot
plt.show()
