#Chapter3 Question 8

# Hot Dog Cookout Calculator

# Assume hot dogs come in packages of 10, and hot dog buns come in packages of 8. 

# Write a program that calculates the number of packages of hot dogs and the number of packages of hot dog buns needed for a cookout, with the minimum amount of leftovers. 

# The program should ask the user for the number of people attending the cookout and the number of hot dogs each person will be given. 

# The program should display the following details:
# •  The minimum number of packages of hot dogs required
# •  The minimum number of packages of hot dog buns required
# •  The number of hot dogs that will be left over
# •  The number of hot dog buns that will be left over
import math

sausages_per_pack = 10
hotdog_buns_per_pack = 8

attendants = int(input("How many people will come to the cookout? "))
hotdogs_per_person = int(input("How many hotdogs per person? "))


tot_amt_sausages_TB = attendants * hotdogs_per_person
tot_amt_buns_TB = attendants * hotdogs_per_person

get_num_sausage_packs_TB = (tot_amt_sausages_TB / sausages_per_pack)
num_sausage_packs_TB = math.ceil(get_num_sausage_packs_TB)
get_num_bun_packs_TB = (tot_amt_buns_TB / hotdog_buns_per_pack)
num_bun_packs_TB = math.ceil(get_num_bun_packs_TB)


rem_sausages = (num_sausage_packs_TB * sausages_per_pack) - (tot_amt_sausages_TB)
rem_buns = (num_bun_packs_TB * hotdog_buns_per_pack) - (tot_amt_buns_TB)

print(f"We need {tot_amt_sausages_TB} sausages, so {num_sausage_packs_TB} packs to serve {hotdogs_per_person} per person, for {attendants} people.")
print(f"We need {tot_amt_buns_TB} buns so {num_bun_packs_TB} packs to serve {hotdogs_per_person} per person, for {attendants} people.")
print(f"We will have {rem_sausages} sausages remaining.")
print(f"We will have {rem_buns} buns remaining.")


