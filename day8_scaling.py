import pandas as pd
from sklearn.preprocessing import MinMaxScaler

data = {
    "Age": [19, 20, 21, 22, 23],
    "Marks": [50, 60, 70, 80, 90]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Feature Scaling
scaler = MinMaxScaler()

scaled_data = scaler.fit_transform(df)

scaled_df = pd.DataFrame(
    scaled_data,
    columns=df.columns
)

print("\nScaled Data:")
print(scaled_df)