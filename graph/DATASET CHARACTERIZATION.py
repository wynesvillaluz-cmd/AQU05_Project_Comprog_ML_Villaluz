import pandas as pd
import matplotlib.pyplot as plt

# LOAD DATASET
df = pd.read_csv("data/Fish.csv")

# CREATE 2x2 SUBPLOTS
fig, axes = plt.subplots(2, 2, figsize=(12,10))

# -----------------------------------
# TOP LEFT — Species Distribution
# -----------------------------------
df['Species'].value_counts().plot(
    kind='bar',
    ax=axes[0,0],
    color='skyblue'
)

axes[0,0].set_title("Species Distribution")
axes[0,0].set_xlabel("Species")
axes[0,0].set_ylabel("Count")

# -----------------------------------
# TOP RIGHT — Weight Distribution
# -----------------------------------
axes[0,1].hist(
    df['Weight'],
    bins=20,
    color='lightgreen',
    edgecolor='black'
)

axes[0,1].set_title("Weight Distribution")
axes[0,1].set_xlabel("Weight")
axes[0,1].set_ylabel("Frequency")

# -----------------------------------
# BOTTOM LEFT — Length Distribution
# -----------------------------------
axes[1,0].hist(
    df['Length3'],
    bins=20,
    color='orange',
    edgecolor='black'
)

axes[1,0].set_title("Length Distribution")
axes[1,0].set_xlabel("Length3")
axes[1,0].set_ylabel("Frequency")

# -----------------------------------
# BOTTOM RIGHT — Height Distribution
# -----------------------------------
axes[1,1].hist(
    df['Height'],
    bins=20,
    color='pink',
    edgecolor='black'
)

axes[1,1].set_title("Height Distribution")
axes[1,1].set_xlabel("Height")
axes[1,1].set_ylabel("Frequency")

# -----------------------------------
# ADJUST LAYOUT
# -----------------------------------
plt.tight_layout()

# SAVE IMAGE
plt.savefig(
    "outputs/dataset_characterization.png",
    dpi=300,
    bbox_inches='tight'
)

# SHOW GRAPH
plt.show()