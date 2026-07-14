import pandas as pd

# Load csv using pd.read_csv()
f1_csv = pd.read_csv("F1 driver and team wins - Monaco.csv")


df_f1 = pd.DataFrame(f1_csv)


#print(df_f1.head())

#print(df_f1.describe())

drfname = df_f1['Driver_Forename']
drsname = df_f1['Driver_Surname']



print(f"{drfname.describe()['top']} {drsname.describe()['top']}")