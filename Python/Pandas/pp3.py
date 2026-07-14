import pandas as pd

df = pd.read_csv('C:\Privacy_Rights_Clearinghouse-Data-Breaches-Export.csv')

# Prints the first 5 rows of the dataframe
#print(df.head())


# Provides basic information about the dataframe
# print(df.info())

# Display summary statistics for numerical columns
#print(df.describe())

# Filter out the breaches that occured due to hacking
#df_filtered = df[df['Type of breach'] == "HACK"]
#print('Filtered records: \n', df_filtered)


df_sorted = df.sort_values(by='Company')
print('Sorted DataFrame: \n', df_sorted)