import pandas as pd

# Use raw string (r"") or double backslashes in the path to avoid escape issues
df = pd.read_csv(r"C:\datasets\originalDataset.csv")  

# Filter rows where 'Team 1' contains "South Africa"
df_sa_stats = df[df['Team 1'].str.contains("South Africa", case=False, na=False)]

# Show first 5 rows of original data
print(df.head())

# Show filtered data (optional)
print(df_sa_stats.head())