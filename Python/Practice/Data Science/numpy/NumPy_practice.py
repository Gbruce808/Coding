import numpy as np

results = [5, 4, 3, 4, 5, 3, 2, 5, 3, 2, 1, 4, 5, 3, 4, 4, 5, 4, 2, 1, 4, 5, 4, 3, 2, 4, 4, 5, 4, 3, 2, 1]
s_results = sorted(results)
mean_results = np.mean(s_results)
median_results  = np.median(s_results)

print(f"The results were {results} but after sorting it, it became: {s_results} after that, we calcualted the mean of said results {mean_results} as well as the median {median_results}")



