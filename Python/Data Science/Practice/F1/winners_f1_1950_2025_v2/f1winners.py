import pandas as pd
import matplotlib.pyplot as plt


# Import CSV using absolute path, dont forget about r
f1winners = pd.read_csv(r"C:\Users\Godfrey\Documents\Coding\Python\Data Science\Practice\F1\winners_f1_1950_2025_v2\winners_f1_1950_2025_v2.csv")


# Create DataFrame from the imported csv file
# stored in the variable named f1winners and naming the dataframe f1winners_df
f1winners_df = pd.DataFrame(f1winners)


# Display datatype inside console
#print(f"\nData Type:\n {type(f1winners_df)}\n")


# Show Dataframe info and the first few rows of the DataFrame
#print(f"\nDisplay info about the DataFrame:\n{f1winners_df.info()}\n")
print(f"\nPreview of first few rows of the DataFrame:\n{f1winners_df.head()}\n")


# Extract "winner_name column"
winner_name = f1winners_df['winner_name']
print(f"\nThis is the content in the 'winner_name' column inside our f1winners_df DataFrame:\n{winner_name.head()}\n")


# This allows us to view a few insights previously not obvious to us.
print(f"\nExploring the column for more information:\n{winner_name.describe()}\n")


# lets take the laps column and use describe on it,
# this should give us an idea of the average amount of laps during a GP throughout history.
laps_col = f1winners_df['laps']
print(f"\nHere is a brief overview regarding the amount of laps raced in a typical GP:\n{laps_col.describe()}\n")


# Display GOAT Driver
print(f"\nThe driver with the most wins in F1 History:\n{winner_name.describe().loc['top']}\n")


# Display Goat Team
win_team = f1winners_df['team']
print(f"The team with the most wins in F1 History is:\n{win_team.describe().loc['top']}\n")




# Check for null values
#print(f"\nChecking to see if there any null values in any of the columns of the DataFrame:\n{f1winners_df.isnull().sum()}\n")




# Show the shape of the DataFrame
#print(f"The shape of this DataFrame is:\n{f1winners_df.shape}\n")




##################




# Display intent
#print("Attempting to filter out everyone but LH")




# Creates a variable to store the most common value in f1winner_df['winner_name']
dup_winner_name = f1winners_df['winner_name'].describe()['top']
print(f"The most wins in F1 History:\n{dup_winner_name}\n")
#print(f"The datatype for dup_winner_name is:\n{type(dup_winner_name)}")




# Creates a new DataFrame that filters out everything that isn't the value stored in dup_winner_name
# We're saying that winner_name_duplicate is f1winners_df but only
# where the value of the "winner_name" column matches the content of dup_winner_name
winner_name_duplicate = f1winners_df['winner_name'] == dup_winner_name
#print(f"What is in winner_name_duplicate:\n{winner_name_duplicate}")
#print(f"The datatype for winner_name_duplicate:\n{type(winner_name_duplicate)}")
print(f"Number of wins: {sum(winner_name_duplicate)}")




# This DataFrame now contains a record of all the GOAT'S race wins.
filtered_df = f1winners_df[winner_name_duplicate]


goat_race_wins = filtered_df








# Information about specific races. Select race by index, default = 0
#print(goat_race_wins.head())


#best_year = goat_race_wins['year']
#best_year = best_year.astype(str)
#print(best_year.describe())


# Canada stats


goat_canada_gp_wins = goat_race_wins[goat_race_wins['grand_prix'] == 'Canada']


canada_year = goat_canada_gp_wins['year']
canada_time = goat_canada_gp_wins['time']






# Canada stats # PLOT
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(canada_year, canada_time, marker='o', linestyle='-', color='b')
ax.set_title("LH's Wins at the Canadian GP Over the Years")
ax.set_xlabel("Year")
ax.set_ylabel("Time")
plt.show()



