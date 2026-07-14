import pandas as pd

# Read in the CSV file from URL
drinks = pd.read_csv('https://raw.githubusercontent.com/sinanuozdemir/principles_of_data_science/master/data/chapter_2/drinks.csv')

# Examine the datas first fove rows
print(drinks.head(), '\n')


print(drinks['continent'].describe(), '\n')
print(drinks['beer_servings'].describe(), '\n')

inf = drinks.dropna()
print(inf.shape)