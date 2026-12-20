
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("aiml_product_reviews.csv")

# Basic analysis
print(df.describe())
df.info()
print(df.isnull().sum())

# Five observations
print("Rows and columns:", df.shape)
print("Duplicates:", df.duplicated().sum())
print("Missing values:", df.isnull().sum().sum())
print("Numeric columns:", df.select_dtypes("number").columns.tolist())
print("Categorical columns:", df.select_dtypes("object").columns.tolist())

# Numeric distributions
df.hist(figsize=(10, 8))
plt.tight_layout()
plt.show()

# Correlation heatmap
sns.heatmap(df.select_dtypes("number").corr(),
            annot=True, cmap="coolwarm")
plt.show()

# Top 10 categories
cols = df.select_dtypes("object").columns
if len(cols) > 0:
    df[cols[0]].value_counts().head(10).plot(kind="bar")
    plt.show()

print("EDA Completed!")
