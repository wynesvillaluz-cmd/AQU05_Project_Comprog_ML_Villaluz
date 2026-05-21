import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Fish.csv")

fig, axes = plt.subplots(2, 2, figsize=(12,10))

# Distribution of Species
df['Species'].value_counts().plot(kind='bar', ax=axes[0,0])
axes[0,0].set_title("Species Distribution")

# Weight Histogram
axes[0,1].hist(df['Weight'], bins=20)
axes[0,1].set_title("Weight Distribution")

# Length Distribution
axes[1,0].hist(df['Length3'], bins=20)
axes[1,0].set_title("Length Distribution")

# Height Distribution
axes[1,1].hist(df['Height'], bins=20)
axes[1,1].set_title("Height Distribution")

plt.tight_layout()
plt.savefig("outputs/dataset_characterization.png")

plt.show()