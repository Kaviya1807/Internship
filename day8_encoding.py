import pandas as pd

data = {
    "Name": ["Kaviya", "Ravi", "Priya", "Arun"],
    "Age": [19, 20, 19, 21],
    "Marks": [85, 90, 78, 95],
    "Department": ["AI", "CSE", "ECE", "AI"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# One-Hot Encoding
encoded_df = pd.get_dummies(
    df,
    columns=["Department"],
    dtype=int
)

print("\nAfter One-Hot Encoding:")
print(encoded_df)