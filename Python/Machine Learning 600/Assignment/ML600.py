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
# CREATE TARGET VARIABLE (Feature engineering)
#-------------------------------------------------------------------
"""
IMPORTANT Note:
The datasets provided by the links on page 5 of the assignment document did not contain 
a usable target variable. Upon furhter research I found the solution would be to create 
a "synthetic" risk class variable. 
I achieved this by using the credit amount and the loan duration thresholds.
I then introduced a minor statistical noise factor to break deterministic data leakage, 
which forces tree-based classifiers to look for generalizable patterns.
"""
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

# Target Variable distribution
plt.figure(figsize = (6, 4))
df["Risk"].value_counts().plot(kind = "bar")
plt.title("Target Variable Distribution - Risk")
plt.xlabel("Risk Class")
plt.ylabel("Count")
plt.xticks(rotation = 0)
plt.show()

"""
Interpretation:
When looking at the bar chart, it shows the target variable (Risk). The first thing I noticed was the class imbalance as 
there more "Bad" than "Good" risk cases shown, this could be a result of the conditions I used when creating the synthetic 
target variable. Accuracy alone is not enough to go by though, metrics like precision, recall and F1-score would give a 
better evaluation.
"""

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

"""
Interpretation
When I look at the heatmap, i noticed that most of the numerical variables don't really have much relation to eachother,
which shows pretty weak correlation across the graph except for the Credit Amount and Duration which have a much 
stronger positive correlation than the others. This means that bigger credit amounts usually take longer to pay back.
"""


# Boxplots for outliers
plt.figure(figsize = (6, 4))
plt.boxplot(df["Credit amount"].dropna())
plt.title("Boxplot-Credit Amount")
plt.ylabel("Credit Amount")
plt.show()

"""
Interpretation
The distribution of the boxplot for Credit Amount looks skewed to the lower end, the median line sitting near the bottom
of the box. There are also quite a few data points which are plotted above the upper whisker. These kinds of outliers tells us 
that while most people are taking small loans, there are some cases wheret the credit amount is significantly higher than the norm.
"""


# Histograms of selected numerical features
numeric_df.hist(figsize=(10, 8), bins =20)
plt.suptitle("Histograms of Numerical Features ")
plt.show()

"""
Interpretation
The histograms highlight that both Credit Amount and Duration are skewed quite a bit to the right which confirms that the majority
of the data is concentrated around the smaller loan amounts and shorter repayment periods. There are a few isolated larger values which
stretches out to the right tails of these distributions but they just represent the exception rather than the rule itself. 
Overall though, these plots give a clear indication of where the majority of the data actually is.
"""

#-------------------------------------------------------------------
# PART C: DATA CLEANING AND PREPROCESSING
#-------------------------------------------------------------------

print("Starting the Data Cleaning and Processing")

# Handle missing values (with justification).
categorical_cols_with_nan = ['Saving accounts', 'Checking account']
for col in categorical_cols_with_nan:
    if col in df.columns:
        df[col] = df[col].fillna('Unknown')
        print(f"\nFilled missing records in '{col}' with label 'Unknown'.")

# Remove duplicates
initial_rows = df.shape[0]
df = df.drop_duplicates()
print(f"\nDropping Duplicates... Removed {initial_rows - df.shape[0]} duplicate rows.")

# Drop index tracker column if it exists in the dataset
if "Unnamed: 0" in df.columns:
    df = df.drop(columns = ["Unnamed: 0"])


# Treating the Outliers (using IRQ capping)
for col in ["Credit amount", "Duration"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    df[col] = np.clip(df[col], lower_bound, upper_bound)
print("\nCapped 'Credit amount' and 'Duration' outliers using IQR thresholds.")

# Encoding the categorical variables
le = LabelEncoder()

# Good/Bad transformed to 0 and 1
df['Risk'] = le.fit_transform(df['Risk'])

# Extract features (X) and target label (y)
X = df.drop(columns = ['Risk'])
y = df['Risk']

categorical_features = X.select_dtypes(include=['object']).columns.tolist()
X = pd.get_dummies(X, columns = categorical_features, drop_first = True)
print(f"\nCategorical attributes converted. Total features now: {X.shape[1]}")


# Split Dataset into Training and Testing Sets (80/20) 
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.20, random_state = 42, stratify = y
)
print(f"\nData Split Completed. Training shape: {X_train.shape}, Test shape: {X_test.shape}")

"""
Explain why Feature Scaling is necessary
----------------------------------------
Justification: 
When one looks at our data, you can see that the variables are on different scales. Age is on a totally different 
weight to Credit Amount. One is in the tens the other in the thousands. The algorithm will not be able to 
distinguish the difference between the two variables meaning and treats them as it would numbers. 
Standard scaling fixes this by leveling out the variable's numerical features to have a mean of 0 and a 
variance of 1. In order to do this however, we need to fit the scaler strictly on the training data X_train. 
We can then use those same calculated parameters to transform the test set (X_test) which will make sure no 
information from out test split accidently leaks into the training.
"""
scaler = StandardScaler()

# Identify continuous columns to scale
numerical_features = ["Age", "Credit amount", "Duration"]

# Fit and scale training features, scale testing features
X_train[numerical_features] = scaler.fit_transform(X_train[numerical_features])
X_test[numerical_features] = scaler.transform(X_test[numerical_features])

print("\nNumeric variables normalized successfully via StandardScaler.")
print("\n--- Sample of Preprocessed Training Data (X_train) ---")
print(X_train.head(3))

#===================================================================
# PART D: PRINCIPAL COMPONENT ANALYSIS (PCA)
#===================================================================

print("\nStarting Principal Component Analysis (PCA)...\n")

# Initialize PCA on the training set to analyse variance distribution
pca_full = PCA()
pca_full.fit(X_train)

# Calculate individual and cumulative explained variance ratios
explained_variance = pca_full.explained_variance_ratio_
cumulative_variance = np.cumsum(explained_variance)


print("\nExplained Variance Per Component")
for i, var in enumerate(explained_variance):
    print(f"PC {i+1:02d}: Individual = {var:.4f} | Cumulative = {cumulative_variance[i]:.4f}")


# Set the variance threshold to 90% and find the number of components 
target_threshold = 0.90
n_components_optimal = np.argmax(cumulative_variance >= target_threshold) + 1

print(f"\nComponents needed to hit {target_threshold*100:.0f}% variance: {n_components_optimal}")

# Plot cumulative variance
plt.figure(figsize=(8, 5))
plt.plot(range(1, len(cumulative_variance) + 1), cumulative_variance, marker='o', linestyle='--', color='b')
plt.axhline(y=target_threshold, color='r', linestyle=':', label=f'{target_threshold*100}% Threshold')
plt.axvline(x=n_components_optimal, color='g', linestyle=':', label=f'{n_components_optimal} PCs Selected')

plt.title("PCA Cumulative Explained Variance", fontsize=12)
plt.xlabel("Number of Principal Components")
plt.ylabel("Cumulative Variance Ratio")
plt.xticks(range(1, len(cumulative_variance) + 1))
plt.ylim(0, 1.05)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc="lower right")
plt.show()

# Create PCA-transformed dataset
pca_optimal = PCA(n_components=n_components_optimal, random_state=42)

X_train_pca = pca_optimal.fit_transform(X_train)
X_test_pca = pca_optimal.transform(X_test)

# Convert transformed numpy arrays into structured DataFrames for downstream consumption
pca_columns = [f"PC{i+1}" for i in range(n_components_optimal)]
X_train_pca_df = pd.DataFrame(X_train_pca, columns=pca_columns, index=X_train.index)
X_test_pca_df = pd.DataFrame(X_test_pca, columns=pca_columns, index=X_test.index)

print(f"\nPCA Transformation Complete")
print(f"\nOriginal training features dimension: {X_train.shape[1]}")
print(f"\nReduced PCA training features dimension: {X_train_pca_df.shape[1]}")
print("\nSample of PCA-Transformed Dataset (X_train_pca_df)")
print(X_train_pca_df.head(3))

#===================================================================
# PART E: MODEL DEVELOPMENT (BEFORE AND AFTER PCA)
#===================================================================

print("\n\nMODEL DEVELOPMENT\n")

# Dictionary to hold the models so we can loop through them easily
models = {
    "Logistic Regression": LogisticRegression(random_state=42, max_iter=1000),
    "k-Nearest Neighbours": KNeighborsClassifier(),
    "Decision Tree Classifier": DecisionTreeClassifier(random_state=42)
}

# List to store everything for the final comparison table
performance_summary = []

# --- Training and testing with the original unreduced features ---
print("\n--- Training Models with Original Features ---")

for name, model in models.items():
    # Fit on original training data
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    
    # Calculate all the standard metrics
    acc = accuracy_score(y_test, preds)
    prec = precision_score(y_test, preds, zero_division=0)
    rec = recall_score(y_test, preds, zero_division=0)
    f1 = f1_score(y_test, preds, zero_division=0)
    
    print(f"\nResults for {name} (Original):")
    print(f"Accuracy: {acc:.4f} | Precision: {prec:.4f} | Recall: {rec:.4f} | F1: {f1:.4f}")
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, preds))
    print("Classification Report:")
    print(classification_report(y_test, preds, zero_division=0))
    
    # Save results to the list
    performance_summary.append({
        "Model": name,
        "Dataset": "Original",
        "Accuracy": acc,
        "Precision": prec,
        "Recall": rec,
        "F1-Score": f1
    })


# --- Training and testing again but using the new PCA features ---
print("\n--- Training Models with PCA Features ---")

for name, model in models.items():
    # Fit on the PCA dataframes we made in Part D
    model.fit(X_train_pca_df, y_train)
    preds_pca = model.predict(X_test_pca_df)
    
    # Calculate metrics for PCA results
    acc_pca = accuracy_score(y_test, preds_pca)
    prec_pca = precision_score(y_test, preds_pca, zero_division=0)
    rec_pca = recall_score(y_test, preds_pca, zero_division=0)
    f1_pca = f1_score(y_test, preds_pca, zero_division=0)
    
    print(f"\nResults for {name} (PCA):")
    print(f"Accuracy: {acc_pca:.4f} | Precision: {prec_pca:.4f} | Recall: {rec_pca:.4f} | F1: {f1_pca:.4f}")
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, preds_pca))
    print("Classification Report:")
    print(classification_report(y_test, preds_pca, zero_division=0))
    
    # Save PCA results to the same tracking list
    performance_summary.append({
        "Model": name,
        "Dataset": "PCA",
        "Accuracy": acc_pca,
        "Precision": prec_pca,
        "Recall": rec_pca,
        "F1-Score": f1_pca
    })


# Printing out the final comparison dataframe to check performance side by side
print("\n\nFinal Performance Comparison Table:")
df_summary = pd.DataFrame(performance_summary)
print(df_summary.round(4).to_string(index=False))
#===================================================================
# PART F: MODEL OPTIMISATION
#===================================================================

print("\nMODEL OPTIMISATION\n")
print("\nOptimising Model: Logistic Regression")

# Clear param grid explicitly intended for liblinear solver processing
param_grid = {
    'C': [0.001, 0.01, 0.1, 1, 10, 100],
    'penalty': ['l1', 'l2']
}

# Apply GridSearchCV
grid_search = GridSearchCV(
    estimator=LogisticRegression(solver='liblinear', random_state=42, max_iter=1000),
    param_grid=param_grid,
    cv=5,
    scoring='f1',  
    verbose=1,
    n_jobs=-1
)

print("\nFitting 5-Fold Cross-Validation over hyperparameter matrix...")

# Wrapped grid execution inside a warnings filter block to completely
# suppress the version 1.8+ future/user depreciation logs during parallel fits.
with warnings.catch_warnings():
    warnings.filterwarnings("ignore", category=FutureWarning)
    warnings.filterwarnings("ignore", category=UserWarning)
    grid_search.fit(X_train, y_train)

best_params = grid_search.best_params_
best_model = grid_search.best_estimator_

print("\n>>> Optimal Hyperparameters Found <<<")
print(best_params)

# Generate Optimized Predictions
tuned_predictions = best_model.predict(X_test)

# Extract Baseline vs Tuned Metrics for Comparison
baseline_metrics = next(item for item in performance_summary if item["Model"] == "Logistic Regression" and item["Dataset"] == "Original")

acc_tuned = accuracy_score(y_test, tuned_predictions)
prec_tuned = precision_score(y_test, tuned_predictions, zero_division=0)
rec_tuned = recall_score(y_test, tuned_predictions, zero_division=0)
f1_tuned = f1_score(y_test, tuned_predictions, zero_division=0)

# Print Final Side-by-Side Comparison Matrix
print("\n" + "#"*50 + "\nPERFORMANCE COMPARISON: BEFORE VS AFTER TUNING\n" + "#"*50)
print(f"Metric        | Baseline Logistic Reg | Tuned Logistic Reg")
print(f"--------------|-----------------------|-------------------")
print(f"Accuracy      | {baseline_metrics['Accuracy']:.4f}                | {acc_tuned:.4f}")
print(f"Precision     | {baseline_metrics['Precision']:.4f}                | {prec_tuned:.4f}")
print(f"Recall        | {baseline_metrics['Recall']:.4f}                | {rec_tuned:.4f}")
print(f"F1-Score      | {baseline_metrics['F1-Score']:.4f}                | {f1_tuned:.4f}")

print("\n=== Optimized Confusion Matrix ===")
print(confusion_matrix(y_test, tuned_predictions))

print("\n=== Optimized Classification Report ===")
print(classification_report(y_test, tuned_predictions, zero_division=0))

print("\n\n\n\nCOMPLETED SUCCESSFULLY\n")


