import pandas as pd

df = pd.read_csv("data/Fish.csv")

df.columns = df.columns.str.strip()

print(df['Species'].unique())

df = df[df['Species'] == 'Perch']

print(df.head())