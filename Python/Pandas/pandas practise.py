import pandas as pd

males = ["godfrey", "Wade", "Wyatt", "Dad"]
females = ["Mom", "Kyle", "Venechia", "Joyce"]

combined_data = list(zip(males, females))

family_dataframe = pd.DataFrame(
    combined_data, 
    columns=['Males', 'Females'] # Specify the column names
)

# FIX: Sort by 'Males' or 'Females' column name
family_dataframe_sorted = family_dataframe.sort_values(by='Males')

print("Original DataFrame:\n", family_dataframe)
print("\nSorted DataFrame (by 'Males'):\n", family_dataframe_sorted)