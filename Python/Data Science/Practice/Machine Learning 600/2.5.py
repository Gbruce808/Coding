import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import mglearn

# Create a variable 'cancer' and store the content of load_breast_cancer() which is a breast cancer dataset 
# which comes witht the sklearn.datasets library
cancer = load_breast_cancer()

# Create scaler variable to store the function StandardScaler() 
# This function takes all data and converts it to the same scale relative to their variances
scaler = StandardScaler()

# We now have the scalar learn the data in the cancer dataset by using '.fit' on (cancer.data)
# .fit is a method from the StandardScaler class of the sklearn.preprocessing library
# .data is an attribute that extracts just the data contained in the cancer dataset. 
scaler.fit(cancer.data)

# Use the .transform() method to apply the learned scaling math to the raw data
# The newly scaled, standardized data is then stored into the X_scaled variable 
X_scaled = scaler.transform(cancer.data)

# Create an instance of the PCA class and set it to reduce the dataset down to the first two principal components
pca = PCA(n_components = 2)

# Have the PCA model analyze .fit(X_scaled) 
# to calculate the top two principal components for dimensionality reduction.
pca.fit(X_scaled)

# transform data onto the first two principal components
X_pca = pca.transform(X_scaled)



print("Original shape: {}".format(str(X_scaled.shape)))
print("Reduced shape: {}".format(str(X_pca.shape)))


plt.figure(figsize = (8, 8))
mglearn.discrete_scatter(X_pca[:, 0], X_pca[:, 1], cancer.target)
plt.legend(cancer.target_names, loc = "best")
plt.gca().set_aspect("equal")
plt.xlabel("First Principal Component")
plt.ylabel("Second Principal Component")

plt.show()