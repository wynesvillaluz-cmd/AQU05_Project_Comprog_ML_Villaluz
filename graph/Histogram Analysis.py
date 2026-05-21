import pandas as pd
import matplotlib.pyplot as plt

# LOAD DATA
df = pd.read_csv("data/Fish.csv")

# CREATE FIGURE
plt.figure(figsize=(8,6))

# HISTOGRAM
plt.hist(df['Weight'], bins=20)

# LABELS
plt.xlabel("Weight")
plt.ylabel("Frequency")

# TITLE
plt.title("Fish Weight Distribution")

# SAVE GRAPH
plt.savefig("outputs/histogram.png")

# SHOW GRAPH
plt.show()