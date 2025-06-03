import pandas as pd

# Replace with your actual file path
df = pd.read_parquet(r"C:\Users\Zenous\Downloads\Dataset\fruit-and-vegetable-image-recognition\data")

# Check the first few rows
print(df.head())
