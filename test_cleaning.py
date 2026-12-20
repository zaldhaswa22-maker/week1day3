
import pandas as pd

df = pd.read_csv("cleaned_data.csv")

assert len(df) > 0
assert df.isnull().sum().sum() == 0
assert not df.duplicated().any()

print("All 3 tests passed!")
