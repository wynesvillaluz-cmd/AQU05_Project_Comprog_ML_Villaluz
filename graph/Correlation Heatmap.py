import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# LOAD DATA
df = pd.read_csv("data/Fish.csv")

# CREATE FIGURE
plt.figure(figsize=(10,8))

# HEATMAP
sns.heatmap(df.corr(numeric_only=True), annot=True)

# TITLE
plt.title("Correlation Heatmap")

# SAVE
plt.savefig("outputs/heatmap.png")

# SHOW GRAPH
plt.show()