import matplotlib.pyplot as plt


numsA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numsB = [1, 4, 5, 2, 5, 15, 3, 5, 9, 7]


fig, ax = plt.subplots(figsize = (10, 6))

ax.plot(numsA, numsB)

plt.show()