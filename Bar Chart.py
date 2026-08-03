import matplotlib.pyplot as plt
import numpy as np

# Data from your YOLOv8 training results
metrics = ['mAP@50', 'Precision', 'Recall', 'Class. Accuracy']
values = [91.2, 87.7, 86.6, 98.8]

# Professional colors (Green for Success, Blue for Tech)
colors = ['#2ea043', '#58a6ff', '#58a6ff', '#238636']

plt.figure(figsize=(10, 6))
bars = plt.bar(metrics, values, color=colors, alpha=0.85)

# Add value labels on top of each bar
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval}%', ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.ylim(0, 110)
plt.ylabel('Percentage (%)', fontsize=12, fontweight='bold')
plt.title('AgriDrone System: AI Performance Results', fontsize=16, fontweight='bold', pad=20)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Save the plot
plt.savefig('performance_results.png', dpi=300)
print("Chart saved as 'performance_results.png'")
plt.show()
