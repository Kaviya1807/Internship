import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Marks": [50, 55, 60, 58, 62, 65, 70, 200]
}

df = pd.DataFrame(data)

# Distribution Plot
sns.histplot(df["Marks"], kde=True)
plt.title("Marks Distribution")
plt.show()

# Box Plot - Find Outliers
sns.boxplot(x=df["Marks"])
plt.title("Marks Outlier Detection")
plt.show()

print("Dataset:")
print(df)

print("\nStatistical Summary:")
print(df.describe())