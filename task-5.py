import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Excel Dataset
df = pd.read_excel("titanic data set.xlsx")

# Display First 5 Rows
print("\nFirst 5 Rows:")
print(df.head())

# Dataset Information
print("\nDataset Info:")
print(df.info())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Value Counts
print("\nGender Distribution:")
print(df['Sex'].value_counts())

print("\nPassenger Class Distribution:")
print(df['Pclass'].value_counts())

# -------------------------------
# Histogram
# -------------------------------
plt.figure(figsize=(8,5))
plt.hist(df['Age'].dropna(), bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# -------------------------------
# Boxplot
# -------------------------------
plt.figure(figsize=(8,5))
sns.boxplot(x=df['Fare'])
plt.title("Fare Boxplot")
plt.show()

# -------------------------------
# Scatter Plot
# -------------------------------
plt.figure(figsize=(8,5))
sns.scatterplot(x='Age', y='Fare', data=df)
plt.title("Age vs Fare")
plt.show()

# -------------------------------
# Pairplot
# -------------------------------
sns.pairplot(
    df[['Age','Fare','Pclass','SibSp','Parch']].dropna()
)
plt.show()

# -------------------------------
# Heatmap
# -------------------------------
plt.figure(figsize=(10,6))
sns.heatmap(
    df.select_dtypes(include='number').corr(),
    annot=True,
    cmap='coolwarm'
)
plt.title("Correlation Heatmap")
plt.show()