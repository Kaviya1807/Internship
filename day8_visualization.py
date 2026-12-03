import matplotlib.pyplot as plt

names = ["Kaviya", "Ravi", "Priya", "Arun", "Divya"]
marks = [85, 90, 78, 95, 88]
ages = [19, 20, 19, 21, 20]

# Line Plot
plt.plot(names, marks, marker="o")
plt.title("Student Marks - Line Plot")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Bar Chart
plt.bar(names, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.scatter(ages, marks)
plt.title("Age vs Marks")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.show()