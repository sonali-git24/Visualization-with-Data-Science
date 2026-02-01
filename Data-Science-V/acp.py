import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
data = pd.read_csv("penguins_lter.csv")

# Display first few rows
print(data.head())
plt.scatter(data['Culmen Length (mm)'], data['Body Mass (g)'], color='blue')
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.title("Culmen Length vs Body Mass")
plt.show()
plt.scatter(data['Culmen Depth (mm)'], data['Body Mass (g)'], color='green')
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Body Mass (g)")
plt.title("Culmen Depth vs Body Mass")
plt.show()
sns.pairplot(data)
plt.show()
# Drop missing values for clean plotting
area_data = data[['Culmen Length (mm)', 'Body Mass (g)']].dropna()

# Sort values for proper area plot
area_data = area_data.sort_values('Culmen Length (mm)')

plt.fill_between(area_data['Culmen Length (mm)'],
                 area_data['Body Mass (g)'],
                 color='orange',
                 alpha=0.6)

plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.title("Area Graph: Culmen Length vs Body Mass")
plt.show()
