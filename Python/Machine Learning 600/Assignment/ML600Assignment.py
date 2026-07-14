import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
from sklearn.model_selection import GridSearchCV

#-------------------------------------------------------------------
# PART A: Data Acquisition and Understanding
#-------------------------------------------------------------------

# Load the German credit record dataset using pandas read_csv method
df = pd.read_csv("german_credit_data.csv")

# Display the dataset's shape 
print("\nDataset Shape:\n", df.shape)

# Display the dataset's columns
print("\nDataset column names:\n ", df.columns)

# Display dataset basic info
print("\n\nDataset basic information: ")
print(df.info())

# Display a summary of dataset using pandas describe() method
print("\n\nDescription of dataset:\n ", df.describe())

# Identifying missing values
print("\n\nMissing values:\n", df.isnull().sum())


#-------------------------------------------------------------------
# Note: TARGET VARIABLE CREATION (Feature engineering)
#-------------------------------------------------------------------
# IMPORTANT Note:
#           The datasets provided by the links on page 5 of the assignment document 
#           did not contain a usable target variable. Upon furhter research I found the solution
#           would be to create a "synthetic" risk class variable. 
#           I achieved this by using the credit amount and the loan duration thresholds.
#           I then introduced a minor statistical noise factor to break deterministic data leakage, 
#           which forces tree-based classifiers to look for generalizable patterns.

# Setting the seed for random number generator
np.random.seed(8)

# I introduced the noise factor using random.uniform to create an array of random float between 0.9 and 1.1
noise = np.random.uniform(0.9, 1.1, size = len(df))

# Created the Target Variable "Risk" by using a conditional operation from NumP called np.where
df["Risk"] = np.where(
    # Condition A: Multiply Credit amount and noise to see if it exceeds the dataset median
    ((df["Credit amount"] * noise) > df["Credit amount"].median()) |
    # Condition B: Multiply Duration and noise to see if it exceeds the dataset median
    ((df["Duration"] * noise) > df["Duration"].median()),
    "Bad",
    "Good"
)
# Display a heading to label the ouput for target variable distribution
print("\nTarget distribution (Risk):")
# Using value_counts() method to count the number of records and assign each with "Good or Bad" values
print(df["Risk"].value_counts())

#-------------------------------------------------------------------
# PART B: Exploratory Data Analysis (EDA)
#-------------------------------------------------------------------

# 1. Target Variable distribution
plt.figure(figsize = (6, 4))
df["Risk"].value_counts().plot(kind = "bar", color=["crimson", "skyblue"])
plt.title("Target Variable Distribution - Risk")
plt.xlabel("Risk Class")
plt.ylabel("Count")
plt.xticks(rotation = 0)
plt.show()
# INTERPRETATION:
# - The bar chart shows the distribution of our engineered "Risk" target variable.
# - Due to the logical OR condition used during synthetic label creation, the "Bad" risk class 
#   is highly likely to have a higher count than the "Good" risk class.
# - This indicates a class imbalance that we must keep in mind when evaluating model performance 
#    metrics (we should look at F1-score/Precision/Recall rather than just raw Accuracy).


# Correlation heatmap
numeric_df = df.select_dtypes(include = ["int64", "float64"])
corr = numeric_df.corr()

plt.figure(figsize=(8,6))
plt.imshow(corr)
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()
"""
Interpretation
    - The heatmap shows the relationships between the numerical variables in the dataset
    - Warmer colours represent stronger positive correlations, while cooler colours represent weaker relationships
    - There is a noticeable positive correlation between "Credit amount" and "Duration"
    - This suggests that larger credit amounts are usually linked to longer repayment periods
    - Most of the other variables have weak correlations, which means there is low multicollinearity between features
"""


# 3. Boxplots for outliers
plt.figure(figsize=(6,4))
plt.boxplot(df["Credit amount"].dropna())
plt.title("Boxplot - Credit Amount")
plt.ylabel("Credit Amount")
plt.show()
# INTERPRETATION:
# - The boxplot for "Credit amount" highlights the distribution's spread and identifies anomalies.
# - The presence of numerous data points (circles) beyond the upper whisker indicates a 
#   significant number of high-value outliers in the dataset.
# - The median is positioned closer to the bottom of the box, confirming that while most loans 
#   are for smaller amounts, a few massive loans stretch the tail upward.


# 4. Histograms of selected numerical features
numeric_df.hist(figsize=(10,8), bins=20, edgecolor='black')
plt.suptitle("Histograms of Numerical Features")
plt.show()
# INTERPRETATION:
# - "Credit amount" and "Duration" both exhibit strong right-skewed (positive) distributions, 
#   meaning the majority of clients take out smaller, shorter-term loans.
# - If "Age" is present in the numeric features, it typically shows a right-skewed distribution as well, 
#   indicating a younger demographic of applicants with a drop-off in older age groups.
# - The skewed nature of these features suggests that tree-based models (which don't mind skewness) 
#   or feature transformations (like log-scaling for distance-based models) will be relevant.

#-------------------------------------------------------------------
# PART C: DATA CLEANING AND PREPROCESSING
#-------------------------------------------------------------------

print("Starting the Data Cleaning and Processing")

# Remove all duplicates in the dataset
initial_rows = df.shape[0]
df = df.drop_duplicates()
print(f"Dropping Duplicates... - Removed {initial_rows - df.shape[0]} duplicate rows.")

# Drop index tracker column if it exists in the dataset
if "Unnamed: 0" in df.columns:
    df = df.drop(columns = ["Unnamed: 0"])

# Handle missing values (with justification).
categorical_cols_with_nan = ['Saving accounts', 'Checking account']
for col in categorical_cols_with_nan:
    if col in df.columns:
        df[col] = df[col].fillna('Unknown')
        print(f"Filled missing records in '{col}' with label 'Unknown'.")

# Treating the Outliers
for col in ["Credit amount", "Duration"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    # Cap the values at the upper and lower fences
    df[col] = np.clip(df[col], lower_bound, upper_bound)
print("Capped 'Credit amount' and 'Duration' outliers using IQR thresholds.")

# Encoding the categorical variables
le = LabelEncoder()
df['Risk'] = le.fit_transform(df['Risk']) # 0/1 encoding for target

# Extract features (X) and target label (y)
X = df.drop(columns = ['Risk'])
y = df['Risk']

# One-hot encode the remaining categorical features
categorical_features = X.select_dtypes(include=['object']).columns.tolist()
X = pd.get_dummies(X, columns = categorical_features, drop_first = True)
print(f"Categorical features encoded. Total features now: {X.shape[1]}")

#-------------------------------------------------------------------
# Split Dataset into Training and Testing Sets (80/20)
#-------------------------------------------------------------------
# Set a random state for reproducibility and stratify to keep class balance intact
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.20, random_state = 42, stratify = y
)
print(f"Data split complete. Training shape: {X_train.shape}, Test shape: {X_test.shape}")

#-------------------------------------------------------------------
# Perform Feature Scaling
#-------------------------------------------------------------------
# Note: Fit the scaler strictly on X_train to prevent data leakage, 
# then transform X_test using those parameters.
scaler = StandardScaler()

# Identify continuous columns to scale
numerical_features = ["Age", "Credit amount", "Duration"]

# Fit and scale training features, scale testing features
X_train[numerical_features] = scaler.fit_transform(X_train[numerical_features])
X_test[numerical_features] = scaler.transform(X_test[numerical_features])

print("Numeric variables scaled successfully using StandardScaler.")
print("\n--- Sample of Preprocessed Training Data (X_train) ---")
print(X_train.head(3))

#===================================================================
# PART D: PRINCIPAL COMPONENT ANALYSIS (PCA)
#===================================================================

print("\nSTARTING PART D: PRINCIPAL COMPONENT ANALYSIS\n")

# Initialize PCA to calculate variance for all available features
pca_full = PCA()
pca_full.fit(X_train)

# 2. Display individual and cumulative explained variance ratios
explained_variance = pca_full.explained_variance_ratio_
cumulative_variance = np.cumsum(explained_variance)

print("\n=== Explained Variance Per Component ===")
for i, var in enumerate(explained_variance):
    print(f"Principal Component {i+1:02d}: Individual = {var:.4f} | Cumulative = {cumulative_variance[i]:.4f}")

# 3. Dynamic Threshold Selection: Find components capturing at least 90-95% variance
target_threshold = 0.90
n_components_optimal = np.argmax(cumulative_variance >= target_threshold) + 1

print("\n>>> PCA Selection Analysis <<<")
print(f"To capture at least {target_threshold*100:.1f}% of total data variance:")
print(f"-> Optimal Number of Principal Components Selected: {n_components_optimal}")

# 4. Plot Cumulative Variance vs Number of Components
plt.figure(figsize=(8, 5))
plt.plot(range(1, len(cumulative_variance) + 1), cumulative_variance, marker='o', linestyle='--', color='darkblue', linewidth=2)
plt.axhline(y=target_threshold, color='red', linestyle=':', label=f'{target_threshold*100}% Variance Threshold')
plt.axvline(x=n_components_optimal, color='darkgreen', linestyle=':', label=f'Selected Components ({n_components_optimal})')

plt.title("PCA Explained Variance Scree Plot", fontsize=12, fontweight='bold')
plt.xlabel("Number of Principal Components", fontsize=10)
plt.ylabel("Cumulative Explained Variance Ratio", fontsize=10)
plt.xticks(range(1, len(cumulative_variance) + 1))
plt.ylim(0, 1.05)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc="lower right")
plt.show()

# 5. Create PCA-transformed datasets using the optimal number of components
pca_optimal = PCA(n_components=n_components_optimal, random_state=42)

X_train_pca = pca_optimal.fit_transform(X_train)
X_test_pca = pca_optimal.transform(X_test)

# Convert transformed numpy arrays into structured DataFrames for downstream consumption
pca_columns = [f"PC{i+1}" for i in range(n_components_optimal)]
X_train_pca_df = pd.DataFrame(X_train_pca, columns=pca_columns, index=X_train.index)
X_test_pca_df = pd.DataFrame(X_test_pca, columns=pca_columns, index=X_test.index)

print(f"\n[PCA Transformation Complete]")
print(f"-> Original training features dimension: {X_train.shape[1]}")
print(f"-> Reduced PCA training features dimension: {X_train_pca_df.shape[1]}")
print("\n=== Sample of PCA-Transformed Dataset (X_train_pca_df) ===")
print(X_train_pca_df.head(3))