import matplotlib.pyplot as plt

# Blood sugar data
blood_sugar_men = [113, 85, 90, 150, 149, 88, 93, 115, 135, 80, 77, 82, 129]
blood_sugar_women = [67, 98, 89, 120, 133, 150, 84, 69, 89, 79, 120, 112, 100]

# Histogram bins (blood sugar ranges)
bins = [80, 100, 125, 150]

# Plot histogram
plt.hist([blood_sugar_men, blood_sugar_women], 
         bins=bins, 
         color=['green','red'], 
         label=['Men','Women'])

# Labels and title
plt.xlabel("Blood Sugar Range")
plt.ylabel("Number of Patients")
plt.title("Blood Sugar Level Chart")
plt.legend()

# Show plot
plt.show()
