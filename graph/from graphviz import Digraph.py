import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle, Polygon

fig, ax = plt.subplots(figsize=(5,12))

# START OVAL
start = Ellipse((0.5, 0.95), 0.6, 0.06,
                edgecolor='black',
                facecolor='white')
ax.add_patch(start)
ax.text(0.5, 0.95, "START",
        ha='center', va='center',
        fontsize=10)

# FUNCTION FOR RECTANGLE BOX
def add_box(y, text):
    rect = Rectangle((0.2, y), 0.6, 0.07,
                     edgecolor='black',
                     facecolor='white')
    ax.add_patch(rect)

    ax.text(0.5, y + 0.035, text,
            ha='center',
            va='center',
            fontsize=9)

# FUNCTION FOR PARALLELOGRAM
def add_para(y, text):
    points = [[0.25, y],
              [0.8, y],
              [0.75, y+0.07],
              [0.2, y+0.07]]

    poly = Polygon(points,
                   closed=True,
                   edgecolor='black',
                   facecolor='white')

    ax.add_patch(poly)

    ax.text(0.5, y + 0.035,
            text,
            ha='center',
            va='center',
            fontsize=9)

# BOXES
add_para(0.83, "Raw Dataset")
add_box(0.72, "Data Ingestion")
add_box(0.61, "Visualization")
add_box(0.50, "Data Cleaning")
add_box(0.39, "Statistical Analysis")
add_box(0.28, "Correlation Analysis")
add_para(0.17, "Results & Interpretation")

# END OVAL
end = Ellipse((0.5, 0.07), 0.6, 0.06,
              edgecolor='black',
              facecolor='white')
ax.add_patch(end)

ax.text(0.5, 0.07, "END",
        ha='center',
        va='center',
        fontsize=10)

# CLEAN STRAIGHT ARROWS

arrows = [
    (0.92, 0.90),
    (0.83, 0.79),
    (0.72, 0.68),
    (0.61, 0.57),
    (0.50, 0.46),
    (0.39, 0.35),
    (0.24, 0.18)
]

for y1, y2 in arrows:
    ax.annotate("",
                xy=(0.5, y2),
                xytext=(0.5, y1),
                arrowprops=dict(
                    arrowstyle='-|>',
                    lw=2,
                    color='black'
                ))

# REMOVE AXIS
ax.set_xlim(0,1)
ax.set_ylim(0,1)

ax.axis('off')

# SAVE IMAGE
plt.savefig("methodology_flowchart.png",
            dpi=300,
            bbox_inches='tight')

plt.show()