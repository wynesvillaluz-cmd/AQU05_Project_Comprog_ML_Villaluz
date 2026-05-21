import matplotlib.pyplot as plt

# CREATE FIGURE
fig, ax = plt.subplots(figsize=(6,10))

# REMOVE AXIS
ax.axis('off')

# BOXES
steps = [
    "Fish Dataset (.csv)",
    "Data Acquisition",
    "Data Validation",
    "Feature Processing",
    "Statistical Computation",
    "Morphometric Analysis",
    "Visualization & Reports"
]

# DRAW BOXES
for i, step in enumerate(steps):

    y = 1 - (i * 0.13)

    ax.text(
        0.5,
        y,
        step,
        ha='center',
        va='center',
        fontsize=12,
        bbox=dict(
            boxstyle="round,pad=0.5",
            edgecolor="darkblue",
            facecolor="lightblue"
        )
    )

    # DRAW ARROWS
    if i < len(steps)-1:
        ax.annotate(
            '',
            xy=(0.5, y-0.08),
            xytext=(0.5, y-0.03),
            arrowprops=dict(arrowstyle='->', lw=2)
        )

# SAVE IMAGE
plt.savefig("outputs/flowchart.png")

# SHOW FLOWCHART
plt.show()