
import numpy as np
import pandas as pd
import sklearn

df = pd.read_csv("data.csv")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isnull().sum())

df = df.drop_duplicates()
df = df.fillna(df.median(numeric_only=True))
df = df.fillna("Unknown")

print("\nCleaned Data:")
print(df)

print("\nAverage:")
print(df.select_dtypes(include=np.number).mean())

df.to_csv("cleaned_data.csv", index=False)

assert df.isnull().sum().sum() == 0
assert not df.duplicated().any()

print("All tests passed!")
