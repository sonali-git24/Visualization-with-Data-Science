import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')
df = sns.load_dataset("penguins")
print(df.head())
print(df.isnull().sum())
plt.figure(figsize=(8,4))
sns.heatmap(df.isnull(), cbar=False, cmap="viridis")
plt.title("Visualization of Missing Values")
plt.show()
# Fill numerical null values with mean
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    df[col].fillna(df[col].mean(), inplace=True)

# Fill categorical null values with mode
cat_cols = df.select_dtypes(include='object').columns
for col in cat_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)
sns.pairplot(df, hue="species")
plt.show()
# Select only numerical columns
numeric_df = df.select_dtypes(include=['int64', 'float64'])

# Create correlation heatmap
plt.figure(figsize=(8,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap (Numerical Features Only)")
plt.show()
plt.figure(figsize=(10,6))
df[num_cols].boxplot()
plt.title("Boxplot of Numerical Features")
plt.show()
