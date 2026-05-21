import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/Fish.csv")

df = df.drop_duplicates()

df = df[
    (df['Species'].isin(['Perch', 'Bream', 'Roach', 'Pike', 'Smelt'])) &
    (df['Weight'] > 200)
]


# ======================
# STATISTICS
# ======================

print("MEAN:", np.mean(df['Weight']))
print("MEDIAN:", np.median(df['Weight']))
print("STD:", np.std(df['Weight']))
print("VAR:", np.var(df['Weight']))

# ======================
# GRAPH 1 - HISTOGRAM
# ======================

plt.figure(1)
plt.hist(df['Weight'], bins=10)
plt.title("Fish Weight Distribution")

plt.show(block=False)
plt.pause(1)
plt.close()

# ======================
# GRAPH 2 - SCATTER
# ======================

plt.figure(2)
sns.scatterplot(data=df, x='Length3', y='Weight', hue='Species')
plt.title("Length vs Weight")

plt.show(block=False)
plt.pause(1)
plt.close()

# ======================
# GRAPH 3 - BOXPLOT
# ======================

plt.figure(3)
sns.boxplot(data=df, x='Species', y='Weight')
plt.title("Weight per Species")

plt.show()
