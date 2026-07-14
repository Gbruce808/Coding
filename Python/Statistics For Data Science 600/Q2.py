import numpy as np
import matplotlib.pyplot as plt

# Setting the random seed to 8
np.random.seed(8)

# Create wait time data for 9000 customers (6000 quick service, 3000 full service) using Poisson distributions
quick_serv = np.random.poisson(lam = 15, size = 6000)
long_serv = np.random.poisson(lam = 45, size = 3000)
cust_wait_time = np.concatenate((quick_serv, long_serv))

#Calculate the true population mean
cust_mean = np.mean(cust_wait_time)
print("Mean waiting time for customers:", cust_mean)

# Plot the population distribution using a histogram
plt.figure(figsize=(10,6))  
plt.hist(cust_wait_time, bins = 40, edgecolor = 'black')
plt.title('Customer Distribution of Waiting Time')
plt.xlabel('Waiting Time (mins)')
plt.ylabel('Frequency')
plt.show()

# Array to store the sample means
sample_means = []


# Create a sampling distribution by taking 500 samples of size n=30
for i in range(500):

    sample = np.random.choice(cust_wait_time, size = 30, replace = False)
    
    # Calculating the mean of each sample and append them to an array of means
    # Calculate the sample mean
    sample_mean = np.mean(sample)

    # Append mean to array
    sample_means.append(sample_mean)

# Convert list to numpy array
sample_means = np.array(sample_means)

# Plot histogram of sample means
plt.figure(figsize=(10,6))

plt.hist(sample_means, bins = 30, edgecolor = 'black')
plt.title('Sample Distribution of Sample Means')
plt.xlabel('Sample Mean Waiting Time (mins)')
plt.ylabel('Frequency')
plt.show()
