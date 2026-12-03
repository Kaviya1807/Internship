import pandas as pd

# Student dataset
data = {
    "Name": ["Kaviya", "Ravi", "Priya", "Arun", "Divya"],
    "Age": [19, 20, 19, 21, 20],
    "Marks": [85, 90, 78, 95, 88]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display dataset
print("Student Dataset:")
print(df)

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Average marks
print("\nAverage Marks:")
print(df["Marks"].mean())