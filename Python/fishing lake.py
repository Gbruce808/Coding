# Named constants for the initial state of the lake
INITIAL_FISH_IN_LAKE = 1000

# Named constants for fish caught each day
FISH_CAUGHT_MONDAY = 50
FISH_CAUGHT_TUESDAY = 30
FISH_CAUGHT_WEDNESDAY = 20
FISH_CAUGHT_THURSDAY = 15
FISH_CAUGHT_FRIDAY = 8

# Calculation for total fish caught by Friday and store it a !variable!
total_fish_caught_by_friday = (
    FISH_CAUGHT_MONDAY +
    FISH_CAUGHT_TUESDAY +
    FISH_CAUGHT_WEDNESDAY +
    FISH_CAUGHT_THURSDAY +
    FISH_CAUGHT_FRIDAY
)

# Calculate the remaining fish in the lake after Friday
fish_remaining_after_friday = INITIAL_FISH_IN_LAKE - total_fish_caught_by_friday

# Print the result
print(f"By Friday, a total of {total_fish_caught_by_friday} fish were caught.")
print(f"There are {fish_remaining_after_friday} fish left in the lake after Friday.")