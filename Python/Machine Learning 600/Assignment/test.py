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
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
from sklearn.model_selection import GridSearchCV

warnings.filterwarnings("ignore")

# ============================================================
# PART A - DATA UNDERSTANDING
# ============================================================

df = pd.read_csv("german_credit_data.csv")

print("\nDataset shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nDataset info:")
print(df.info())

print("\nSummary stats:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

# ------------------------------------------------------------
# Create synthetic target variable
# ------------------------------------------------------------

# dataset did not include a proper target column
# so a simple risk label was created

np.random.seed(8)

noise = np.random.uniform(0.9, 1.1, len(df))

df["Risk"] = np.where(
    ((df["Credit amount"] * noise) > df["Credit amount"].median()) |
    ((df["Duration"] * noise) > df["Duration"].median()),
    "Bad",
    "Good"
)

print("\nRisk distribution:")
print(df["Risk"].value_counts())

# ============================================================
# PART B - EXPLORATORY DATA ANALYSIS
# ============================================================

# Target distribution
plt.figure(figsize=(6,4))

df["Risk"].value_counts().plot(kind="bar")

plt.title("Risk Distribution")
plt.xlabel("Risk")
plt.ylabel("Count")
plt.xticks(rotation=0)

plt.show()

# Interpretation:
# The chart shows more bad cases than good ones.
# The classes are not perfectly balanced which could
# affect model performance later on.


# ------------------------------------------------------------
# Correlation heatmap
# ------------------------------------------------------------

numeric_df = df.select_dtypes(include=["int64", "float64"])

corr = numeric_df.corr()

plt.figure(figsize=(8,6))

plt.imshow(corr, cmap="coolwarm", interpolation="nearest")

plt.colorbar()

plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)

plt.title("Correlation Heatmap")

plt.show()

# Interpretation:
# Most variables have weak correlations.
# Credit amount and duration seem to have
# the strongest positive relationship.


# ------------------------------------------------------------
# Boxplot
# ------------------------------------------------------------

plt.figure(figsize=(6,4))

plt.boxplot(df["Credit amount"].dropna())

plt.title("Credit Amount Boxplot")
plt.ylabel("Credit Amount")

plt.show()

# Interpretation:
# There are several outliers above the upper whisker.
# Most loans are smaller values while a few are much larger.


# ------------------------------------------------------------
# Histograms
# ------------------------------------------------------------

numeric_df.hist(figsize=(10,8), bins=20)

plt.suptitle("Numerical Feature Histograms")

plt.show()

# Interpretation:
# Most numerical features are skewed to the right.
# Smaller values appear more often than larger ones.


# ============================================================
# PART C - CLEANING AND PREPROCESSING
# ============================================================

print("\nStarting preprocessing...\n")

# fill missing account values
cols_with_missing = ["Saving accounts", "Checking account"]

for col in cols_with_missing:

    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

        print(f"Filled missing values in {col}")

# remove duplicates
before = df.shape[0]

df = df.drop_duplicates()

after = df.shape[0]

print(f"\nRemoved {before - after} duplicate rows")

# remove unwanted index column if it exists
if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)

# ------------------------------------------------------------
# Outlier handling using IQR
# ------------------------------------------------------------

for col in ["Credit amount", "Duration"]:

    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    df[col] = np.clip(df[col], lower, upper)

print("\nOutliers capped using IQR")

# ------------------------------------------------------------
# Encode target variable
# ------------------------------------------------------------

le = LabelEncoder()

df["Risk"] = le.fit_transform(df["Risk"])

# split features and target
X = df.drop(columns=["Risk"])
y = df["Risk"]

# one-hot encoding
cat_cols = X.select_dtypes(include=["object"]).columns

X = pd.get_dummies(X, columns=cat_cols, drop_first=True)

print("\nEncoding completed")
print("Feature count:", X.shape[1])

# ------------------------------------------------------------
# Train-test split
# ------------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTrain/Test split complete")
print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)

# ------------------------------------------------------------
# Feature scaling
# ------------------------------------------------------------

# scaling helps keep variables on the same range

scaler = StandardScaler()

num_cols = ["Age", "Credit amount", "Duration"]

X_train[num_cols] = scaler.fit_transform(X_train[num_cols])

X_test[num_cols] = scaler.transform(X_test[num_cols])

print("\nScaling complete")

print("\nSample training data:")
print(X_train.head(3))

# ============================================================
# PART D - PCA
# ============================================================

print("\nRunning PCA...\n")

# fit PCA first so we can inspect variance
pca_check = PCA()

pca_check.fit(X_train)

variance_ratio = pca_check.explained_variance_ratio_

cumulative_variance = np.cumsum(variance_ratio)

print("Explained variance:")

for i in range(len(variance_ratio)):

    print(
        f"PC{i+1}: "
        f"{variance_ratio[i]:.4f} "
        f"(Cumulative: {cumulative_variance[i]:.4f})"
    )

# find number of components for 90%
components_needed = 0

for i in range(len(cumulative_variance)):

    if cumulative_variance[i] >= 0.90:
        components_needed = i + 1
        break

print("\nComponents needed:", components_needed)

# variance graph
plt.figure(figsize=(7,4))

plt.plot(
    range(1, len(cumulative_variance)+1),
    cumulative_variance,
    marker="o"
)

plt.title("PCA Explained Variance")
plt.xlabel("Components")
plt.ylabel("Cumulative Variance")

plt.grid()

plt.show()

# final PCA model
pca = PCA(
    n_components=components_needed,
    random_state=8
)

X_train_pca = pca.fit_transform(X_train)

X_test_pca = pca.transform(X_test)

# convert back to dataframes
pca_columns = [f"PC{i+1}" for i in range(components_needed)]

X_train_pca_df = pd.DataFrame(
    X_train_pca,
    columns=pca_columns,
    index=X_train.index
)

X_test_pca_df = pd.DataFrame(
    X_test_pca,
    columns=pca_columns,
    index=X_test.index
)

print("\nPCA completed")

print(
    f"Reduced from {X_train.shape[1]} "
    f"features to {X_train_pca_df.shape[1]}"
)

print("\nPCA sample:")
print(X_train_pca_df.head(3))

# ============================================================
# PART E - MODEL TRAINING
# ============================================================

print("\nTraining models...\n")

results = []

# ------------------------------------------------------------
# ORIGINAL DATA
# ------------------------------------------------------------

print("Using original dataset\n")

# Logistic Regression
lr_model = LogisticRegression(
    random_state=8,
    max_iter=1000
)

lr_model.fit(X_train, y_train)

lr_preds = lr_model.predict(X_test)

print("Logistic Regression confusion matrix:")
print(confusion_matrix(y_test, lr_preds))

results.append({
    "Model": "Logistic Regression",
    "Dataset": "Original",
    "Accuracy": accuracy_score(y_test, lr_preds),
    "Precision": precision_score(y_test, lr_preds, zero_division=0),
    "Recall": recall_score(y_test, lr_preds, zero_division=0),
    "F1": f1_score(y_test, lr_preds, zero_division=0)
})

# KNN
knn_model = KNeighborsClassifier()

knn_model.fit(X_train, y_train)

knn_preds = knn_model.predict(X_test)

results.append({
    "Model": "KNN",
    "Dataset": "Original",
    "Accuracy": accuracy_score(y_test, knn_preds),
    "Precision": precision_score(y_test, knn_preds, zero_division=0),
    "Recall": recall_score(y_test, knn_preds, zero_division=0),
    "F1": f1_score(y_test, knn_preds, zero_division=0)
})

# Decision Tree
tree_model = DecisionTreeClassifier(random_state=8)

tree_model.fit(X_train, y_train)

tree_preds = tree_model.predict(X_test)

results.append({
    "Model": "Decision Tree",
    "Dataset": "Original",
    "Accuracy": accuracy_score(y_test, tree_preds),
    "Precision": precision_score(y_test, tree_preds, zero_division=0),
    "Recall": recall_score(y_test, tree_preds, zero_division=0),
    "F1": f1_score(y_test, tree_preds, zero_division=0)
})

# ------------------------------------------------------------
# PCA DATA
# ------------------------------------------------------------

print("\nUsing PCA dataset\n")

# Logistic Regression PCA
lr_pca = LogisticRegression(
    random_state=8,
    max_iter=1000
)

lr_pca.fit(X_train_pca_df, y_train)

lr_pca_preds = lr_pca.predict(X_test_pca_df)

results.append({
    "Model": "Logistic Regression",
    "Dataset": "PCA",
    "Accuracy": accuracy_score(y_test, lr_pca_preds),
    "Precision": precision_score(y_test, lr_pca_preds, zero_division=0),
    "Recall": recall_score(y_test, lr_pca_preds, zero_division=0),
    "F1": f1_score(y_test, lr_pca_preds, zero_division=0)
})

# KNN PCA
knn_pca = KNeighborsClassifier()

knn_pca.fit(X_train_pca_df, y_train)

knn_pca_preds = knn_pca.predict(X_test_pca_df)

results.append({
    "Model": "KNN",
    "Dataset": "PCA",
    "Accuracy": accuracy_score(y_test, knn_pca_preds),
    "Precision": precision_score(y_test, knn_pca_preds, zero_division=0),
    "Recall": recall_score(y_test, knn_pca_preds, zero_division=0),
    "F1": f1_score(y_test, knn_pca_preds, zero_division=0)
})

# Decision Tree PCA
tree_pca = DecisionTreeClassifier(random_state=8)

tree_pca.fit(X_train_pca_df, y_train)

tree_pca_preds = tree_pca.predict(X_test_pca_df)

results.append({
    "Model": "Decision Tree",
    "Dataset": "PCA",
    "Accuracy": accuracy_score(y_test, tree_pca_preds),
    "Precision": precision_score(y_test, tree_pca_preds, zero_division=0),
    "Recall": recall_score(y_test, tree_pca_preds, zero_division=0),
    "F1": f1_score(y_test, tree_pca_preds, zero_division=0)
})

# ------------------------------------------------------------
# Summary table
# ------------------------------------------------------------

summary = pd.DataFrame(results)

print("\nPerformance summary:\n")

print(summary.round(4).to_string(index=False))

# ============================================================
# PART F - MODEL OPTIMISATION
# ============================================================

print("\nOptimising Logistic Regression...\n")

param_grid = {
    "C": [0.001, 0.01, 0.1, 1, 10, 100],
    "penalty": ["l1", "l2"]
}

grid = GridSearchCV(
    estimator=LogisticRegression(
        solver="liblinear",
        random_state=8,
        max_iter=1000
    ),
    param_grid=param_grid,
    cv=5,
    scoring="f1",
    verbose=1,
    n_jobs=-1
)

grid.fit(X_train, y_train)

best_model = grid.best_estimator_

print("\nBest parameters:")
print(grid.best_params_)

# predictions after tuning
tuned_preds = best_model.predict(X_test)

tuned_acc = accuracy_score(y_test, tuned_preds)
tuned_prec = precision_score(y_test, tuned_preds, zero_division=0)
tuned_rec = recall_score(y_test, tuned_preds, zero_division=0)
tuned_f1 = f1_score(y_test, tuned_preds, zero_division=0)

# baseline from original logistic regression
base_acc = results[0]["Accuracy"]
base_prec = results[0]["Precision"]
base_rec = results[0]["Recall"]
base_f1 = results[0]["F1"]

print("\nBefore vs After Tuning:\n")

print(f"Accuracy  : {base_acc:.4f} -> {tuned_acc:.4f}")
print(f"Precision : {base_prec:.4f} -> {tuned_prec:.4f}")
print(f"Recall    : {base_rec:.4f} -> {tuned_rec:.4f}")
print(f"F1 Score  : {base_f1:.4f} -> {tuned_f1:.4f}")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, tuned_preds))

print("\nClassification Report:")
print(classification_report(
    y_test,
    tuned_preds,
    zero_division=0
))

print("\nDone.")

