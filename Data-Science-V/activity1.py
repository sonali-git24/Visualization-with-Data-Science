# Import libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
HouseDF = pd.read_csv('USA_Housing.csv')

# View data
print(HouseDF.head())
print(HouseDF.info())
print(HouseDF.columns)

# Pair plot (numerical columns only)
sns.pairplot(HouseDF)
plt.show()

# Correlation heatmap
plt.figure(figsize=(10,6))
sns.heatmap(HouseDF.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()
