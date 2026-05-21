import pandas as pd
import matplotlib.pyplot as plt

import pandas as pd
import matplotlib.pyplot as plt

# LOAD DATA
df = pd.read_csv("data/Fish.csv")

# FILTER (optional)
df = df[df['Species'] == 'Perch']

# SELECT COLUMNS
data = df[['Weight', 'Length3', 'Height', 'Width']]

# FIGURE
plt.figure(figsize=(10,6))

# BOXPLOT WITH COLORS
box = plt.boxplot(
    data.values,
    patch_artist=True,
    labels=data.columns
)

# COLORS
colors = ['skyblue', 'lightgreen', 'orange', 'pink']

for patch, color in zip(box['boxes'], colors):
    patch.set_facecolor(color)

# STYLE OUTLIERS
for median in box['medians']:
    median.set_color('black')

# TITLE
plt.title("Statistical Analysis of Fish Morphometric Variables")

# GRID
plt.grid(True, linestyle='--', alpha=0.5)

# SAVE
plt.savefig(
    "outputs/statistical_boxplot_colored.png",
    dpi=300,
    bbox_inches='tight'
)

# SHOW
plt.show()