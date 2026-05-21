import matplotlib.pyplot as plt

# PROGRAM OUTCOMES
program_outcomes = [
    'PO1',
    'PO2',
    'PO3',
    'PO4',
    'PO5',
    'PO6'
]

# PERFORMANCE VALUES
values = [100, 100, 100, 95, 100, 98]

# CREATE GRAPH
plt.figure(figsize=(10,6))

bars = plt.bar(
    program_outcomes,
    values,
    color=[
        'skyblue',
        'lightgreen',
        'orange',
        'pink',
        'violet',
        'gold'
    ]
)

# LABELS
plt.xlabel("Program Outcomes")
plt.ylabel("Completion Percentage")
plt.title("Program Outcomes and Dataset Characteristics")

# VALUE LABELS
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 1,
        f'{height}%',
        ha='center'
    )

# LIMITS
plt.ylim(0,110)

# GRID
plt.grid(axis='y', linestyle='--', alpha=0.5)

# SAVE
plt.savefig(
    "outputs/program_outcomes_graph.png",
    dpi=300,
    bbox_inches='tight'
)

# SHOW
plt.show()