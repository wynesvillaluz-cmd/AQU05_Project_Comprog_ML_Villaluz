import pandas as pd
import matplotlib.pyplot as plt

# LOAD DATA
df = pd.read_csv("data/Fish.csv")

# CREATE FIGURE
plt.figure(figsize=(8,6))

# SCATTER PLOT
plt.scatter(df['Length3'], df['Weight'])

# LABELS
plt.xlabel("Length3")
plt.ylabel("Weight")

# TITLE
plt.title("Fish Length vs Weight")

# SAVE GRAPH
plt.savefig("outputs/scatter.png")

# SHOW GRAPH
plt.show()