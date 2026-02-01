# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read data from CSV file
df = pd.read_csv("country_vaccinations.csv")

# Display first 10 rows
print("First 10 rows of the dataset:")
print(df.head(10))

# Check for any null values in each column
print("\nNull values in each column:")
print(df.isnull().sum())

# Visualize missing values using a heatmap (subset for performance)
subset = df.iloc[:100, :]  # first 100 rows for faster plotting
plt.figure(figsize=(12, 8))
sns.heatmap(subset.isnull(), cbar=False, cmap="viridis")
plt.title("Missing Values Heatmap")
plt.show()

# Drop rows where all values are NaN
df.dropna(how="all", inplace=True)

# Separate numeric columns
numeric_cols = df.select_dtypes(include=np.number).columns

# Backward fill numeric columns
df[numeric_cols] = df[numeric_cols].bfill()

# Interpolate numeric columns
df[numeric_cols] = df[numeric_cols].interpolate()

# Optional: Drop remaining rows with any NaN values
df_cleaned = df.dropna()

# Display first 10 rows of cleaned data
print("\nFirst 10 rows after cleaning missing values:")
print(df_cleaned.head(10))
