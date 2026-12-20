<<<<<<< HEAD

import numpy as np
import pandas as pd
import sklearn

# 1. Load the dataset
df = pd.read_csv("data.csv")

print("ORIGINAL DATA")
print(df.head())

# 2. Inspect the dataset
print("\nShape:", df.shape)
print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Fill missing values
for col in df.columns:
    if df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            mode = df[col].mode()
            df[col] = df[col].fillna(
                mode.iloc[0] if not mode.empty else "Unknown"
            )

# 5. NumPy calculations
numbers = df.select_dtypes(include=np.number)

print("\nColumn Averages:")
print(numbers.mean())

# 6. Display cleaned data
print("\nCLEANED DATA")
print(df)

# 7. Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# 8. Final checks
assert df.isnull().sum().sum() == 0
assert not df.duplicated().any()

print("\nAll tests passed!")
print("Scikit-Learn version:", sklearn.__version__)
print("Cleaned dataset saved successfully.")
=======

import numpy as np
import pandas as pd
import sklearn

# 1. Load the dataset
df = pd.read_csv("data.csv")

print("ORIGINAL DATA")
print(df.head())

# 2. Inspect the dataset
print("\nShape:", df.shape)
print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Fill missing values
for col in df.columns:
    if df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            mode = df[col].mode()
            df[col] = df[col].fillna(
                mode.iloc[0] if not mode.empty else "Unknown"
            )

# 5. NumPy calculations
numbers = df.select_dtypes(include=np.number)

print("\nColumn Averages:")
print(numbers.mean())

# 6. Display cleaned data
print("\nCLEANED DATA")
print(df)

# 7. Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# 8. Final checks
assert df.isnull().sum().sum() == 0
assert not df.duplicated().any()

print("\nAll tests passed!")
print("Scikit-Learn version:", sklearn.__version__)
print("Cleaned dataset saved successfully.")
>>>>>>> f512ab39e1bab7d24d48ee86efe9956f26b9d231
