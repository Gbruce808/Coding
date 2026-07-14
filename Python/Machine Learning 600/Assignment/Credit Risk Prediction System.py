import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
from sklearn.model_selection import GridSearchCV
import warnings
warnings.filterwarnings("ignore")

#-------------------------------------------------------------------
# PART A: Data Acquisition and Understanding
#-------------------------------------------------------------------

# Loading the csv for german credit score dataset 
df = pd.read_csv("german_credit_data.csv")

# Display the shape of the dataset 
print("\nDataset Shape:\n", df.shape)

# Display the columns in the dataset
print("\nDataset column names:\n ", df.columns)

# Display the basic information about the dataset
print("\nBasic Dataset inforamtion:\n", df.info())

# Display a summary of dataset
print("\n\nDescription of dataset:\n ", df.describe())

# Identifying missing values
print("\n\nMissing values:\n", df.isnull().sum())

# CREATE TARGET VARIABLE (Feature engineering)
# !IMPORTANT!
# The datasets provided by the links on page 5 of the assignment document did not contain 
# a usable target variable. Upon furhter research I found the solution would be to make 
# a fake target variable.
# I achieved this by using the credit amount and the loan duration thresholds.
# I then introduced a minor statistical noise factor to break deterministic data leakage, 
# which forces tree-based classifiers to look for generalizable patterns.

# Setting the seed for random number generator
np.random.seed(8)

# Adding noise factor using random.uniform to create an array of random floats between 0.9 and 1.1
noise = np.random.uniform(0.9, 1.1, size = len(df))

# Using the conditional operations from NumPy (np.where()) I was able to create the Target Variable called "Risk"
df["Risk"] = np.where(
    # Condition A: Multiply Credit amount and noise to see if it exceeds the dataset median
    # Condition B: Multiply Duration and noise to see if it exceeds the dataset median
    ((df["Credit amount"] * noise) > df["Credit amount"].median()) | ((df["Duration"] * noise) > df["Duration"].median()),
    "Bad", "Good")

# Display heading to label the target variable distribution output
print("\nTarget distribution (Risk):")

# Using value_counts() method to count the number of records and assign each with "Good or Bad" values
print(df["Risk"].value_counts())

#-------------------------------------------------------------------
# PART B: Exploratory Data Analysis (EDA)
#-------------------------------------------------------------------

# Target Variable distribution
plt.figure(figsize = (6, 4))
df["Risk"].value_counts().plot(kind = "bar")
plt.title("Target Variable Distribution - Risk")
plt.xlabel("Risk Class")
plt.ylabel("Count")
plt.xticks(rotation = 0)
plt.show()
# Interpretation:
# When looking at the bar chart, it shows the target variable (Risk). The first thing I noticed was the class imbalance as 
# there more "Bad" than "Good" risk cases shown, this could be a result of the conditions I used when creating the synthetic 
# target variable. Accuracy alone is not enough to go by though, metrics like precision, recall and F1-score would give a better evaluation.


# Correlation heatmap
numeric_df = df.select_dtypes(include = ["int64", "float64"])
corr = numeric_df.corr()

plt.figure(figsize = (8, 6))
plt.imshow(corr, cmap='coolwarm', interpolation ='nearest')
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()
# Interpretation
# When I look at the heatmap, i noticed that most of the numerical variables don't really have much relation to eachother,
# which shows pretty weak correlation across the graph except for the Credit Amount and Duration which have a much 
# stronger positive correlation than the others. This means that bigger credit amounts usually take longer to pay back.


# Boxplots for outliers
plt.figure(figsize = (6, 4))
plt.boxplot(df["Credit amount"].dropna())
plt.title("Boxplot-Credit Amount")
plt.ylabel("Credit Amount")
plt.show()
# Interpretation
# The distribution of the boxplot for Credit Amount looks skewed to the lower end, the median line sitting near the bottom
# of the box. There are also quite a few data points which are plotted above the upper whisker. These kinds of outliers tells us 
# that while most people are taking small loans, there are some cases wheret the credit amount is significantly higher than the norm.


# Histograms of selected numerical features
numeric_df.hist(figsize=(10, 8), bins =20)
plt.suptitle("Histograms of Numerical Features ")
plt.show()
# Interpretation
# The histograms highlight that both Credit Amount and Duration are skewed quite a bit to the right which confirms that the majority
# of the data is concentrated around the smaller loan amounts and shorter repayment periods. There are a few isolated larger values which
# stretches out to the right tails of these distributions but they just represent the exception rather than the rule itself. 
# Overall though, these plots give a clear indication of where the majority of the data actually is.



#-------------------------------------------------------------------
# PART C: DATA CLEANING AND PREPROCESSING
#-------------------------------------------------------------------

print("Starting the Data Cleaning and Processing")

# Handle missing values (with justification).
# Justification: For the saving and checking accounts, missing values could just mean that the person doesnt have that account at that specific bank.
# If I drop all those rows a large piece of the dataset will be lost and filling them in with the most common account type would be a wild assumption about their money.
# So I rather filled it with "Unknown" to keep the data safe and let the model treat it as its own seperate catergory.
categorical_cols_nan = ['Saving accounts', 'Checking account']
for col in categorical_cols_nan:
    if col in df.columns:
        df[col] = df[col].fillna('Unknown')
        print(f"\nFilled missing records in '{col}' with label 'Unknown'.")

# Remove all the duplicates
initial_rows = df.shape[0]
df = df.drop_duplicates()
print(f"\nDropping Duplicates... Removed {initial_rows - df.shape[0]} duplicate rows.")

# Drop index tracker column if it exists in the dataset
if "Unnamed: 0" in df.columns:
    df = df.drop(columns = ["Unnamed: 0"])

# Treating the Outliers (using IQR capping)
for col in ["Credit amount", "Duration"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    df[col] = np.clip(df[col], lower_bound, upper_bound)
print("\nCapped Credit Amount and Duration outliers using IQR thresholds.")

# Encoding the categorical variables
le = LabelEncoder()

# Encode target variable (0 = Bad, 1 = Good depending on how alphabet fits)
df['Risk'] = le.fit_transform(df['Risk'])

# Extract features (X) and target label (y)
X = df.drop(columns = ['Risk'])
y = df['Risk']

# Encode categorical variables.
cat_features = X.select_dtypes(include=['object']).columns.tolist()
X = pd.get_dummies(X, columns = cat_features, drop_first = True)
print(f"One-hot encoding done. New features count: {X.shape[1]}")

# Split Dataset into Training and Testing Sets (80/20) 
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.20, random_state = 42, stratify = y)
print(f"\nData Split Completed. Training shape: {X_train.shape}, Test shape: {X_test.shape}")

#=========================================
# Explain why Feature Scaling is necessary
#=========================================
# Justification: 
# When one looks at our data, you can see that the variables are on different scales. Age is on a totally different 
# weight to Credit Amount. One is in the tens the other in the thousands. The model will think Credit Amount is way 
# more important just because the numbers are bigger. Standard scaling fixes this by leveling out the variable's 
# numerical features to have a mean of 0 and a variance of 1. 
# In order to do this however, we need to fit the scaler strictly on the training data X_train. 
# We can then use those same calculated parameters to transform the test set (X_test) which will make sure no 
# information from out test split accidently leaks into the training.

scaler = StandardScaler()

# Identify continuous columns to scale
numerical_features = ["Age", "Credit amount", "Duration"]

# Fit and scale training features, scale testing features
X_train[numerical_features] = scaler.fit_transform(X_train[numerical_features])
X_test[numerical_features] = scaler.transform(X_test[numerical_features])

print("\nContinuous features scaled with StandardScaler.")
print("\n--- Sample of Preprocessed Training Data (X_train) ---")
print(X_train.head(3))

#===================================================================
# PART D: PRINCIPAL COMPONENT ANALYSIS (PCA)
#===================================================================

print("\nStarting Principal Component Analysis (PCA)...\n")

# Apply PCA to scaled data.
# Fit PCA first to see how much variance we're getting across components
pca_full = PCA()
pca_full.fit(X_train)

# Get the individual and cumulative variance scores
explained_variance = pca_full.explained_variance_ratio_
cumulative_variance = np.cumsum(explained_variance)

# Display explained variance ratio.
print("\nExplained Variance Per Component:")
for i, var in enumerate(explained_variance):
    print(f"PC {i+1}: Individual = {var:.4f}, Cumulative = {cumulative_variance[i]:.4f}")


# Loop through cumulative variance to find where it crosses 90%
threshold = 0.90
n_components = 0

for i, cum_var in enumerate(cumulative_variance):
    if cum_var >= threshold:
        n_components = i + 1  # Add 1 since index starts at 0
        break

print(f"Number of components needed for 90% variance: {n_components}")


# Plot cumulative variance.
plt.figure(figsize=(7, 4))
plt.plot(range(1, len(cumulative_variance) + 1), cumulative_variance, marker='o', color='b')
plt.title("PCA Cumulative Explained Variance")
plt.xlabel("Number of Principal Components")
plt.ylabel("Cumulative Variance Ratio")
plt.grid(True)
plt.show()

# Create the final PCA model with the number of components we found
pca = PCA(n_components=n_components, random_state=8)

X_train_pca = pca.fit_transform(X_train)
X_test_pca = pca.transform(X_test)

# Put them back into dataframes so we can use them for training models easily
pca_cols = [f"PC{i+1}" for i in range(n_components)]
X_train_pca_df = pd.DataFrame(X_train_pca, columns=pca_cols, index=X_train.index)
X_test_pca_df = pd.DataFrame(X_test_pca, columns=pca_cols, index=X_test.index)

print("PCA reduction done.")
print(f"Features reduced from {X_train.shape[1]} down to {X_train_pca_df.shape[1]}")
print("\n--- Sample of PCA Training Data ---")
print(X_train_pca_df.head(3))

#===================================================================
# PART E: MODEL DEVELOPMENT (BEFORE AND AFTER PCA)
#===================================================================
print("Training Models")

# Track scores to print a table at the end
scores_tracked = []

# ORIGINAL DATA RUNS
print("\nRunning on Raw Data\n")

# Logistic Regression
# Added max_iter because the default 100 threw a convergence warning
log_reg_raw = LogisticRegression(random_state = 8, max_iter = 1000)
log_reg_raw.fit(X_train, y_train)
lr_raw_preds = log_reg_raw.predict(X_test)

print("LR Raw Confusion Matrix:")
print(confusion_matrix(y_test, lr_raw_preds))

scores_tracked.append({
    "Model": "Logistic Regression", "Dataset": "Original",
    "Accuracy": accuracy_score(y_test, lr_raw_preds),
    "Precision": precision_score(y_test, lr_raw_preds, zero_division = 0),
    "Recall": recall_score(y_test, lr_raw_preds, zero_division = 0),
    "F1-Score": f1_score(y_test, lr_raw_preds, zero_division = 0)
})

# KNN
knn_raw = KNeighborsClassifier()
knn_raw.fit(X_train, y_train)
knn_raw_preds = knn_raw.predict(X_test)

scores_tracked.append({
    "Model": "k-Nearest Neihgbours", "Dataset": "Original",
    "Accuracy": accuracy_score(y_test, knn_raw_preds),
    "Precision": precision_score(y_test, knn_raw_preds, zero_division = 0),
    "Recall": recall_score(y_test, knn_raw_preds, zero_division = 0),
    "F1-Score": f1_score(y_test, knn_raw_preds, zero_division = 0)
})

# Decision Tree
tree_raw = DecisionTreeClassifier(random_state = 8)
tree_raw.fit(X_train, y_train)
tree_raw_preds = tree_raw.predict(X_test)

scores_tracked.append({
    "Model": "Decision Tree", "Dataset": "Original",
    "Accuracy": accuracy_score(y_test, tree_raw_preds),
    "Precision": precision_score(y_test, tree_raw_preds, zero_division = 0),
    "Recall": recall_score(y_test, tree_raw_preds, zero_division = 0),
    "F1-Score": f1_score(y_test, tree_raw_preds, zero_division = 0)
})

# PCA DATA RUNS
print("\nRunning on PCA Data...")

# Logistic Regression (PCA)
log_reg_pca = LogisticRegression(random_state = 8, max_iter = 1000)
log_reg_pca.fit(X_train_pca_df, y_train)
lr_pca_preds = log_reg_pca.predict(X_test_pca_df)

scores_tracked.append({
    "Model": "Logistic Regression", "Dataset": "PCA",
    "Accuracy": accuracy_score(y_test, lr_pca_preds),
    "Precision": precision_score(y_test, lr_pca_preds, zero_division = 0),
    "Recall": recall_score(y_test, lr_pca_preds, zero_division = 0),
    "F1-Score": f1_score(y_test, lr_pca_preds, zero_division = 0)
})

# KNN (PCA)
knn_pca = KNeighborsClassifier()
knn_pca.fit(X_train_pca_df, y_train)
knn_pca_preds = knn_pca.predict(X_test_pca_df)

scores_tracked.append({
    "Model": "k-Nearest Neihgbours", "Dataset": "PCA",
    "Accuracy": accuracy_score(y_test, knn_pca_preds),
    "Precision": precision_score(y_test, knn_pca_preds, zero_division = 0),
    "Recall": recall_score(y_test, knn_pca_preds, zero_division = 0),
    "F1-Score": f1_score(y_test, knn_pca_preds, zero_division = 0)
})

# Decision Tree (PCA)
tree_pca = DecisionTreeClassifier(random_state=8)
tree_pca.fit(X_train_pca_df, y_train)
tree_pca_preds = tree_pca.predict(X_test_pca_df)

scores_tracked.append({
    "Model": "Decision Tree", "Dataset": "PCA",
    "Accuracy": accuracy_score(y_test, tree_pca_preds),
    "Precision": precision_score(y_test, tree_pca_preds, zero_division = 0),
    "Recall": recall_score(y_test, tree_pca_preds, zero_division = 0),
    "F1-Score": f1_score(y_test, tree_pca_preds, zero_division = 0)
})

# Final Printout Table
print("\nPerformance Summary Table: \n")
summary_df = pd.DataFrame(scores_tracked)
print(summary_df.round(4).to_string(index = False))

#===================================================================
# PART F: MODEL OPTIMISATION
#===================================================================

print("\n--- Model Optimisation ---")
print("Tuning Logistic Regression parameters...")

# Basic parameter choices to look at
param_grid = {
    'C': [0.001, 0.01, 0.1, 1, 10, 100],
    'penalty': ['l1', 'l2']
}

# Run grid search with our project seed (8)
grid_search = GridSearchCV(
    estimator=LogisticRegression(solver='liblinear', random_state=8, max_iter=1000),
    param_grid=param_grid,
    cv=5,
    scoring='f1',  
    verbose=1,
    n_jobs=-1
)

grid_search.fit(X_train, y_train)

best_params = grid_search.best_params_
best_model = grid_search.best_estimator_

print("\nBest Parameters found:")
print(best_params)

# Test the optimized model
tuned_predictions = best_model.predict(X_test)

acc_tuned = accuracy_score(y_test, tuned_predictions)
prec_tuned = precision_score(y_test, tuned_predictions, zero_division=0)
rec_tuned = recall_score(y_test, tuned_predictions, zero_division=0)
f1_tuned = f1_score(y_test, tuned_predictions, zero_division=0)

# Get baseline metrics from our scores_tracked list using position index
# Since Logistic Regression was the first model we appended in Part E, it sits at index 0
baseline_acc = scores_tracked[0]["Accuracy"]
baseline_prec = scores_tracked[0]["Precision"]
baseline_rec = scores_tracked[0]["Recall"]
baseline_f1 = scores_tracked[0]["F1-Score"]

# Simple side by side comparison printout
print("\nBefore vs After Tuning Comparison:")
print(f"Accuracy:  Baseline = {baseline_acc:.4f} | Tuned = {acc_tuned:.4f}")
print(f"Precision: Baseline = {baseline_prec:.4f} | Tuned = {prec_tuned:.4f}")
print(f"Recall:    Baseline = {baseline_rec:.4f} | Tuned = {rec_tuned:.4f}")
print(f"F1-Score:  Baseline = {baseline_f1:.4f} | Tuned = {f1_tuned:.4f}")

print("\nTuned Confusion Matrix:")
print(confusion_matrix(y_test, tuned_predictions))

print("\nTuned Classification Report:")
print(classification_report(y_test, tuned_predictions, zero_division=0))

print("\nCompleted successfully.")