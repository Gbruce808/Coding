import pandas as pd

# Creating a DataFrame from a dictionary
# Remember that dictionaries are key value pairs so their construction is that of 
# dictionary_name = {'key_name' : 'key_value'}
data = {
    'Name' : ['Alice', 'Bob', 'Charlie'],
    'Age'  : [25, 30, 35],
    'City' : ['New York', 'San Francisco', 'Los Angelese']
}

# Now that our dictionary has been created it, we can now turn it into a Dataframe 
# df is the name of the DataFrame for this example and we use pd.DataFrame() and the dictionary name in parenthesis (data)
df = pd.DataFrame(data)


# Creating a DataFrame from a CSV file, we wont be using this in this example for just so we know how to import a csv file. 
# something to consider is the location of the file you're importing, you might need to specify a directory or url the dataset resides in. 
# df = pd.read_csv('data.csv')

# Displaying the first few rows of the DataFrame
print(f"\nHead of DataFrame:\n{df.head()}\n")


# Getting basic Statistics about the DataFrame
print(f"\nBasic description of DataFrame:\n{df.describe()}\n")


# Accessing columns and rows
# Use the dataframe_name['column_name'] to access columns
# Use the dataframe_name.iloc[row_number] to access rows by index
age_column = df['Age']
row_0 = df.iloc[0]
print(f"\nThe Age Column\n{age_column}\n")
print(f"\nRow 0 contains:\n{row_0}\n")


# Adding a new Column to the DataFrame
df['Salary'] = [50000, 60000, 70000]
print(f"\nThe newly added column:\n{df['Salary']}\n")
print(f"Updated Table head:\n{df.head()}\n")



# Filtering Rows
# Use dataframe_name[dataframe_name['column_name'] condition to be met] 
# to filter the DataFrame for any specific value.
filtered_df = df[df['Age'] > 30]
print(f"\nFiltered Rows above 'Age' 30:\n{filtered_df}\n")

# Grouping and Aggregation
grouped_df = df.groupby("City").mean(numeric_only = True)
print(f"\nGrouped by City:\n{grouped_df}\n")

# Check for missing values
print(f"\nAre there any Null Values in the DataFrame:(True for if there is, False if not)\n{df.isnull()}\n")

# Dropping rows with missing values
df_cleaned = df.dropna()

# Filling missing values with a specific value
df_filled = df.fillna(0)

# Writing DataFrame to CSV file
df.to_csv('output.csv', index=False)



