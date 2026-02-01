# Import necessary libraries
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Birth rate data for July
# -----------------------------
# Days and birth rates
july_days = [1,2,3,4,5,6,7,8,9,10]
july_birth = [12,15,14,13,16,18,17,16,19,20]

# Line plot for July
plt.plot(july_days, july_birth, marker='o', linestyle='--', color='blue', linewidth=2)
plt.title("Birth Rate in July")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.grid(True)
plt.show()

# -----------------------------
# 2️⃣ Birth rate data for August
# -----------------------------
august_days = [1,2,3,4,5,6,7,8,9,10]
august_birth = [14,16,15,17,18,19,18,20,21,22]

# Line plot for August
plt.plot(august_days, august_birth, marker='s', linestyle='-.', color='green', linewidth=2)
plt.title("Birth Rate in August")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.grid(True)
plt.show()

# -----------------------------
# 3️⃣ Compare July and August together
# -----------------------------
plt.plot(july_days, july_birth, marker='o', linestyle='--', color='blue', linewidth=2, label='July')
plt.plot(august_days, august_birth, marker='s', linestyle='-.', color='green', linewidth=2, label='August')
plt.title("Birth Rate Comparison: July vs August")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# 4️⃣ Plot y = 6x^2 + x + 1 for x = 1 to 10
# -----------------------------
x_values = [1,2,3,4,5,6,7,8,9,10]
y_values = [6*x**2 + x + 1 for x in x_values]

plt.plot(x_values, y_values, marker='o', linestyle='-', color='red', linewidth=2)
plt.title("y = 6x^2 + x + 1")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.show()
