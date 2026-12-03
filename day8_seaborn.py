import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Age": [19, 20, 19, 21, 20],
    "Marks": [85, 90, 78, 95, 88],
    "Attendance": [90, 95, 80, 98, 92]
}

df = pd.DataFrame(data)

# Scatter Plot
sns.scatterplot(data=df, x="Age", y="Marks")
plt.title("Age vs Marks")
plt.show()

# Heatmap - Correlation
correlation = df.corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Feature Correlation")
plt.show()