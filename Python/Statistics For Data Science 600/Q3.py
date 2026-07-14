import pandas as pd 
import numpy as np
from scipy.stats import chi2_contingency

### Create a contingency table ###
# Create dictionary to store Data provided
data = {
    "Pass": [145, 120],
    "Fail": [55, 80]
}

# Create a dataframe 
observed = pd.DataFrame(
    data,
    index=["In-Person Students", "Online Students"]
)

print("Obeserved Contingency Tables: ")
print(observed)



### Row and column totals ###
# Add row totals
observed["Row total"] = observed.sum(axis = 1)

# Add column totals
column_totals = observed.sum(axis = 0)

print("\nTable with Row Totals:")
print(observed)

print("\nColumn Totals:")
print(column_totals)



# Use only the orignal observed frequencies
observed_values = np.array([[145, 55], [120, 80]])

chi2, p, dof, expected = chi2_contingency(observed_values)

### Display results ###
print("\nDegrees of Freedom:")
print(dof)

print("Expected Frequencies: ")
print(expected)

print("\nChi-Square Test Statistics: ")
print(chi2)

print("\nP-values:")
print(p)



### conclusion ###
alpha = 0.05

print("\n Conclusion:")

if p < alpha:
    print("Reject the null hypothesis.")
    print("There is a significant association between study mode and student performance.")
else:
    print("Fail to reject the null hypothesis.")
    print("There is no significant association between study mode and student performance.")