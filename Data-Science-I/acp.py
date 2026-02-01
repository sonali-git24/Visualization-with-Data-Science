import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv('penguins_lter.csv')
print(data.head())
print(data.isnull().any())
print(data.isnull().sum())
print(sns.heatmap(data.isnull()))
numeric_cols = ['Culmen Depth (mm)', 'Culmen Length (mm)', 
                'Flipper Length (mm)', 'Body Mass (g)', 
                'Delta 13 C (o/oo)', 'Delta 15 N (o/oo)']

for col in numeric_cols:
    data[col].fillna(data[col].mean(), inplace=True)
data['Gender'].fillna(data['Gender'].mode()[0], inplace=True)

# Drop unnecessary column
data.drop('Comments', axis=1, inplace=True)

# Check if any missing values remain
print(data.isnull().sum())