
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

<<<<<<< Updated upstream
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
=======
# 1. Create sample student dataset
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Maths": [80, 70, 90, 60, 85],
    "Science": [75, 85, 95, 65, 80],
    "English": [70, 80, 85, 75, 90]
}

df = pd.DataFrame(data)

# 2. Display dataset
print("Student Dataset:")
print(df)

print("\nDataset Information:")
print(df.describe())

# 3. Calculate average marks using NumPy
df["Average"] = np.mean(df[["Maths", "Science", "English"]], axis=1)

print("\nAverage Marks:")
print(df[["Student", "Average"]])

# 4. Bar chart
plt.figure()
plt.bar(df["Student"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("bar_chart.png")
plt.show()

# 5. Line graph
plt.figure()
plt.plot(df["Student"], df["Average"], marker="o")
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("line_graph.png")
plt.show()

# 6. Histogram
plt.figure()
plt.hist(df["Average"], bins=5)
plt.title("Distribution of Marks")
plt.xlabel("Average Marks")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.show()

# 7. Scatter plot
plt.figure()
plt.scatter(df["Maths"], df["Science"])
plt.title("Maths vs Science Marks")
plt.xlabel("Maths")
plt.ylabel("Science")
plt.savefig("scatter_plot.png")
plt.show()

# 8. Seaborn heatmap
plt.figure()
sns.heatmap(df[["Maths", "Science", "English"]].corr(),
            annot=True, cmap="coolwarm")
plt.title("Subject Correlation")
plt.savefig("heatmap.png")
plt.show()

print("\nAll visualisations completed successfully!")
>>>>>>> Stashed changes
