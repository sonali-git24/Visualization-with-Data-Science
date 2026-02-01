# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Birth rate data for July
# -----------------------------
# Create a simple DataFrame
july_data = {
    'Day': [1,2,3,4,5,6,7,8,9,10],
    'Birth Rate': [12,15,14,13,16,18,17,16,19,20]
}
july_df = pd.DataFrame(july_data)

# Bar plot for July
plt.bar(july_df['Day'], july_df['Birth Rate'], color='blue', edgecolor='black', width=0.6)
plt.title("Birth Rate in July")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.show()

# -----------------------------
# 2️⃣ Birth rate data for August
# -----------------------------
august_data = {
    'Day': [1,2,3,4,5,6,7,8,9,10],
    'Birth Rate': [14,16,15,17,18,19,18,20,21,22]
}
august_df = pd.DataFrame(august_data)

# Bar plot for August
plt.bar(august_df['Day'], august_df['Birth Rate'], color='green', edgecolor='black', width=0.6)
plt.title("Birth Rate in August")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.show()

# -----------------------------
# 3️⃣ Compare July and August in same plot
# -----------------------------
# Simple comparison: plot two sets of bars slightly shifted
days = july_df['Day']

plt.bar([d - 0.2 for d in days], july_df['Birth Rate'], color='blue', width=0.4, label='July')
plt.bar([d + 0.2 for d in days], august_df['Birth Rate'], color='green', width=0.4, label='August')

plt.title("Birth Rate Comparison: July vs August")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.legend()
plt.show()
