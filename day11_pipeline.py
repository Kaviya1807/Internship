
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Student Dataset
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                    2, 3, 4, 5, 6, 7, 8, 9, 1, 10],
    "Attendance": [40, 45, 50, 55, 60, 65, 70, 75, 85, 95,
                   50, 55, 60, 65, 70, 80, 85, 90, 30, 98],
    "Previous_Marks": [20, 25, 30, 35, 45, 50, 60, 70, 80, 90,
                       25, 35, 40, 50, 55, 65, 75, 85, 15, 95],
    "Result": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1,
               0, 0, 0, 1, 1, 1, 1, 1, 0, 1]
}

df = pd.DataFrame(data)

# Features and Target
X = df[["Study_Hours", "Attendance", "Previous_Marks"]]
y = df["Result"]

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create ML Pipeline
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

# Train Model
pipeline.fit(X_train, y_train)

# Evaluate Model
predictions = pipeline.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("DAY 11 ML PIPELINE")
print("Actual:", y_test.values)
print("Predicted:", predictions)
print("Accuracy:", accuracy)

# Save Model
joblib.dump(pipeline, "model.joblib")

print("\nModel saved successfully!")
