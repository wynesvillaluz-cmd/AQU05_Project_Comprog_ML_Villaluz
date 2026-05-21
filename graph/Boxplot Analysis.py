import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# LOAD DATA
df = pd.read_csv("data/Fish.csv")

# CREATE FIGURE
plt.figure(figsize=(10,6))

# BOXPLOT
sns.boxplot(data=df[['Weight','Length1','Length2','Length3','Height','Width']])

# TITLE
plt.title("Morphometric Outlier Detection")

# SAVE IMAGE
plt.savefig("outputs/boxplot.png")

# SHOW GRAPH
plt.show()