import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

population_size = 100000
population = np.random.exponential(scale=2, size=population_size)

# 2. Function to demonstrate CLT
def central_limit_theorem(data, sample_size, iterations):
    sample_means = []
    
    for _ in range(iterations):
        
        sample = np.random.choice(data, size=sample_size)
        
        sample_means.append(np.mean(sample))
        
    return sample_means

samples_count = 1000
sample_sizes = [5, 20, 100]


plt.figure(figsize=(15, 5))

plt.subplot(1, 4, 1)
sns.histplot(population, bins=30, kde=True, color='red')
plt.title("Original Population\n(Exponential)")


for i, size in enumerate(sample_sizes):
    means = central_limit_theorem(population, size, samples_count)
    
    plt.subplot(1, 4, i + 2)
    sns.histplot(means, bins=30, kde=True, color='blue')
    plt.title(f"Sample Means\n(Sample Size = {size})")

plt.tight_layout()
plt.show()