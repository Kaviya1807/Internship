
import pandas as pd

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

print("STUDENT DATASET")
print(df)

print("\nPass/Fail Count")
print(df["Result"].value_counts())

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Features and Target
X = df[["Study_Hours", "Attendance", "Previous_Marks"]]
y = df["Result"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train Logistic Regression
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

print("\nLOGISTIC REGRESSION RESULTS")
print("Actual Results:", y_test.values)
print("Predicted Results:", y_pred)

print("\nLogistic Regression completed!")

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Decision Tree Model
dt_model = DecisionTreeClassifier(random_state=42)
dt_model.fit(X_train, y_train)

dt_pred = dt_model.predict(X_test)

print("\nDECISION TREE RESULTS")
print("Actual:", y_test.values)
print("Predicted:", dt_pred)

# Random Forest Model
rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

print("\nRANDOM FOREST RESULTS")
print("Actual:", y_test.values)
print("Predicted:", rf_pred)

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Compare all three models
models = {
    "Logistic Regression": y_pred,
    "Decision Tree": dt_pred,
    "Random Forest": rf_pred
}

print("\nMODEL COMPARISON")
print("-" * 75)
print(f"{'Model':<22} {'Accuracy':<12} {'Precision':<12} {'Recall':<12} {'F1 Score':<12}")
print("-" * 75)

for name, predictions in models.items():
    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    print(f"{name:<22} {accuracy:<12.2f} {precision:<12.2f} {recall:<12.2f} {f1:<12.2f}")

import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Confusion Matrix for Random Forest
cm = confusion_matrix(y_test, rf_pred)

print("\nCONFUSION MATRIX")
print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Fail", "Pass"]
)

display.plot(cmap="Blues")
plt.title("Random Forest Confusion Matrix")
plt.show()

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

# K-Nearest Neighbours Model
knn_model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=3)
)

knn_model.fit(X_train, y_train)

knn_pred = knn_model.predict(X_test)

print("\nKNN RESULTS")
print("Actual:", y_test.values)
print("Predicted:", knn_pred)

from sklearn.model_selection import cross_val_score

# 5-Fold Cross Validation
cv_scores = cross_val_score(
    rf_model,
    X,
    y,
    cv=5,
    scoring="accuracy"
)

print("\nCROSS VALIDATION RESULTS")
print("Fold Scores:", cv_scores)
print("Average Accuracy:", cv_scores.mean())

from sklearn.model_selection import GridSearchCV

# Hyperparameter settings to test
param_grid = {
    "n_estimators": [50, 100, 150],
    "max_depth": [None, 2, 3, 4]
}

# Grid Search
grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring="accuracy"
)

grid_search.fit(X_train, y_train)

print("\nGRID SEARCH RESULTS")
print("Best Parameters:", grid_search.best_params_)
print("Best CV Accuracy:", grid_search.best_score_)

print("\nFINAL MODEL EXPLANATION")

print("1. Logistic Regression, Decision Tree and Random Forest")
print("   achieved the same test metrics on our small dataset.")

print("2. Random Forest combines multiple decision trees")
print("   and can capture complex patterns.")

print("3. More real-world student data is needed to identify")
print("   which model generalizes best.")
