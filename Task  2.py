import numpy as np
import matplotlib.pyplot as plt

# -------------------------
# Part 1: Latency Data
# -------------------------
latency = np.array([12, 15, 14, 18, 13, 20, 15, 16, 17, 19])

mean_latency = np.mean(latency)
range_latency = np.max(latency) - np.min(latency)
variance_latency = np.var(latency, ddof=1)   # Sample variance
std_latency = np.std(latency, ddof=1)        # Sample standard deviation

print("Latency Data Analysis")
print("Mean:", mean_latency)
print("Range:", range_latency)
print("Variance:", variance_latency)
print("Standard Deviation:", std_latency)

# -------------------------
# Part 2: Time Comparison
# -------------------------
morning = np.array([10, 12, 11, 13, 12])
afternoon = np.array([18, 20, 22, 19, 21])
evening = np.array([14, 16, 15, 17, 16])

print("\nStandard Deviation by Time of Day")
print("Morning SD:", np.std(morning, ddof=1))
print("Afternoon SD:", np.std(afternoon, ddof=1))
print("Evening SD:", np.std(evening, ddof=1))

# -------------------------
# Part 3: CPU Usage
# -------------------------
cpu_usage = np.array([45, 50, 55, 60, 85, 90, 40, 42, 88, 92])

variance_cpu = np.var(cpu_usage, ddof=1)
std_cpu = np.std(cpu_usage, ddof=1)

print("\nCPU Usage Analysis")
print("Variance:", variance_cpu)
print("Standard Deviation:", std_cpu)

# Histogram
plt.hist(cpu_usage, bins=5, edgecolor='black')
plt.title("CPU Usage Histogram")
plt.xlabel("CPU Usage (%)")
plt.ylabel("Frequency")
plt.show()
