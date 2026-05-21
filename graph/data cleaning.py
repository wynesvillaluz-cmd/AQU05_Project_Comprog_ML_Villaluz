import pandas as pd

# Load dataset
df = pd.read_csv("data/Fish.csv")

# 1. Remove duplicates
df = df.drop_duplicates()

# 2. Remove missing values
df = df.dropna()

# 3. Filter species (Perch only)
df = df[df['Species'] == 'Perch']

# 4. Reset index (optional but clean looking)
df = df.reset_index(drop=True)

# 5. Check result
print(df.head())
print(df.info())