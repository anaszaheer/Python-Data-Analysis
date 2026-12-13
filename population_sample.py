import numpy as np

# Population: scores of 1000 students
population = np.random.randint(40, 100, 1000)

# Sample: randomly select 50 students
sample = np.random.choice(population, 50, replace=False)

print("Population: ", len(population))
print("Sample: ", len(sample))
print("Sample Mean: ", np.mean(sample))