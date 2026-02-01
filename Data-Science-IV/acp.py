# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Load the dataset
# -----------------------------
# Replace 'penguins_lter.csv' with your dataset path
data = pd.read_csv('penguins_lter.csv')

# -----------------------------
# 2️⃣ Features to plot
# -----------------------------
features = ['Culmen Length (mm)', 'Culmen Depth (mm)', 
            'Flipper Length (mm)', 'Body Mass (g)']

# Custom bins and colors for each feature
bins_dict = {
    'Culmen Length (mm)': 15,  # number of bins
    'Culmen Depth (mm)': 12,
    'Flipper Length (mm)': 15,
    'Body Mass (g)': 20
}

colors_dict = {
    'Culmen Length (mm)': 'skyblue',
    'Culmen Depth (mm)': 'lightgreen',
    'Flipper Length (mm)': 'orange',
    'Body Mass (g)': 'pink'
}

# -----------------------------
# 3️⃣ Plot histograms
# -----------------------------
for feature in features:
    plt.figure(figsize=(8,5))
    plt.hist(data[feature].dropna(),       # drop missing values
             bins=bins_dict[feature],      # number of bins
             color=colors_dict[feature],  # bar color
             edgecolor='black')            # bar border color
    plt.title(f'Histogram of {feature}')
    plt.xlabel(feature)
    plt.ylabel('Count')
    plt.grid(True)
    plt.show()
