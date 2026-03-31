import matplotlib.pyplot as plt

# Data
data = {
    'MCTS_1s': {'MCTS_WINS': 14, 'A*_WINS': 6},
    'MCTS_2s': {'MCTS_WINS': 16, 'A*_WINS': 4},
    'MCTS_3s': {'MCTS_WINS': 17, 'A*_WINS': 3},
    'MCTS_4s': {'MCTS_WINS': 19, 'A*_WINS': 1},
    'MCTS_5s': {'MCTS_WINS': 20, 'A*_WINS': 0}
}

# Extract data
labels = list(data.keys())
mcts_wins = [data[label]['MCTS_WINS'] for label in labels]
astar_wins = [data[label]['A*_WINS'] for label in labels]

# Plot
x = range(len(labels))
bar_width = 0.35
fig, ax = plt.subplots()
rects1 = ax.bar(x, mcts_wins, bar_width, label='MCTS Wins')
rects2 = ax.bar([i + bar_width for i in x], astar_wins, bar_width, label='A* Wins')

# Add labels, title, and legend
ax.set_xlabel('Time Limit (seconds)')
ax.set_ylabel('Number of Wins')
ax.set_title('MCTS vs A* Wins')
ax.set_xticks([i + bar_width / 2 for i in x])
ax.set_xticklabels(labels)
ax.legend()

# Add value labels on top of the bars
def add_labels(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate('{}'.format(height),
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom')

add_labels(rects1)
add_labels(rects2)

plt.tight_layout()
plt.show()
