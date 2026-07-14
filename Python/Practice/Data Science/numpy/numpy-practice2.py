import numpy as np

temps = [31, 32, 32, 31, 28, 29, 31, 38, 32, 31, 30, 29, 30, 31, 26]

mean = np.mean(temps)
squared_differences = []

for temperature in temps:
    difference = temperature - mean
    squared_difference = difference**2
    squared_differences.append(squared_difference)
average_squared_difference = np.mean(squared_differences)
standard_deviation = np.sqrt(average_squared_difference)

print(standard_deviation)