import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(6, 8))

ax.set_xlim(0, 10)
ax.set_ylim(0, 16)
ax.axis("off")

steps = [
    "Fish Market\nDataset",
    "Data\nIngestion",
    "Data\nPreprocessing",
    "Statistical\nAnalysis",
    "Correlation\nAnalysis",
    "Data\nVisualization",
    "Result\nInterpretation"
]

y = [14, 12, 10, 8, 6, 4, 2]

for i in range(len(steps)):

    box = FancyBboxPatch(
        (3, y[i]),
        4,
        1.0,
        boxstyle="round,pad=0.15",
        fc="white",
        ec="black",
        linewidth=1.5
    )

    ax.add_patch(box)

    ax.text(
        5,
        y[i] + 0.5,
        steps[i],
        ha="center",
        va="center",
        fontsize=10
    )

    if i < len(steps)-1:
        ax.annotate(
            "",
            xy=(5, y[i+1]+1),
            xytext=(5, y[i]),
            arrowprops=dict(
                arrowstyle="->",
                lw=1.8
            )
        )

plt.title(
    "System Architecture",
    fontsize=12
)

plt.tight_layout()

plt.savefig(
    "system_architecture_small.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

fig, ax = plt.subplots(figsize=(6, 8))

ax.set_xlim(0, 10)
ax.set_ylim(0, 15)
ax.axis("off")

boxes = [
    ("MainController\n(Workflow Orchestrator)", 13),
    ("DatasetLoader\nData Loading Layer", 10.5),
    ("DataPreprocessor\nData Preprocessing Layer", 8),
    ("StatisticalAnalyzer\nStatistical Computation\n& Analysis Layer", 5.5),
    ("VisualizationGenerator\nVisualization & Output Layer", 3),
    ("ResultInterpreter\nInterpretation Layer", 0.5)
]

for i, (label, y) in enumerate(boxes):

    rect = Rectangle(
        (1.5, y),
        7,
        1.5,
        linewidth=2,
        edgecolor="black",
        facecolor="white"
    )

    ax.add_patch(rect)

    ax.text(
        5,
        y + 0.75,
        label,
        ha="center",
        va="center",
        fontsize=10
    )

    if i < len(boxes)-1:

        ax.annotate(
            "",
            xy=(5, boxes[i+1][1]+1.5),
            xytext=(5, y),
            arrowprops=dict(
                arrowstyle="-|>",
                lw=2
            )
        )

plt.title(
    "Object-Oriented Programming Design",
    fontsize=13,
    pad=20
)

plt.tight_layout()

plt.savefig(
    "oop_design.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()