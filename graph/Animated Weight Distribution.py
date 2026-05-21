import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# LOAD DATA
df = pd.read_csv("data/Fish.csv")

# CREATE FIGURE
fig, ax = plt.subplots()

x = []
y = []

# ANIMATION FUNCTION
def animate(i):

    x.append(i)
    y.append(df['Weight'].iloc[i])

    ax.clear()

    ax.plot(x, y)

    ax.set_title("Animated Weight Distribution")
    ax.set_xlabel("Index")
    ax.set_ylabel("Weight")

# CREATE ANIMATION
ani = FuncAnimation(
    fig,
    animate,
    frames=len(df),
    interval=200
)

# SAVE GIF
ani.save(
    "outputs/animation.gif",
    writer='pillow'
)

# SHOW
plt.show()