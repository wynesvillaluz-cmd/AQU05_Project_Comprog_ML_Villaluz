import pandas as pd
import matplotlib.pyplot as plt

# LOAD DATASET
df = pd.read_csv("data/Fish.csv")

# OPTIONAL FILTER
df = df[df['Species'] == 'Perch']

# CREATE FIGURE
plt.figure(figsize=(8,5))

# HISTOGRAM
plt.hist(
    df['Weight'],
    bins=20,
    color='skyblue',
    edgecolor='black'
)

# TITLES
plt.title("Weight Distribution")
plt.xlabel("Weight")
plt.ylabel("Frequency")

# GRID
plt.grid(
    True,
    linestyle='--',
    alpha=0.5
)

# SAVE IMAGE
plt.savefig(
    "outputs/weight_histogram.png",
    dpi=300,
    bbox_inches='tight'
)

# SHOW GRAPH
plt.show()