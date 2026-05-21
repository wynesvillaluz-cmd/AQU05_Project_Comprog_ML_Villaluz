import pandas as pd

df = pd.read_csv("data/Fish.csv")

stats = df.describe()

print(stats)

stats.to_csv("outputs/descriptive_statistics.csv")