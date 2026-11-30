import numpy as np
import matplotlib
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt

# Define categories (X-axis labels)
groups = ['qsort', 'basicmath', 'bitcnt', 'susan', 'sha', 'fft', 'crc32', 'strsearch', 'dijkstra', 'mean']

# Define bar labels and values (Replace these with actual values)
bar_labels = ['NVCache', 'VWT', 'VWBckpt', 'ColdStore', 'HybCache']
values = np.random.rand(5, 10) * 100  # Replace with actual data

bar_width = 0.15  # Adjust bar width based on spacing
x = np.arange(len(groups))  # X-axis positions

# Define colors for each bar category
colors = ['blue', 'orange', 'green', 'red', 'purple']

# Create the grouped bars
plt.figure(figsize=(12, 6))  # Set figure size
for i in range(5):  # Loop through 5 bars per group
    plt.bar(x + (i - 2) * bar_width, values[i], width=bar_width, label=bar_labels[i], color=colors[i])

# Labels and formatting
plt.xlabel('Benchmarks')
plt.ylabel('Performance')
plt.title('perf')
plt.xticks(x, groups, rotation=45)  # Rotate x-axis labels for readability
plt.legend()  # Show legend
# Saves as a high-quality PNG file
plt.savefig("perf.png", dpi=300, bbox_inches='tight')
# Display plot
plt.show()


