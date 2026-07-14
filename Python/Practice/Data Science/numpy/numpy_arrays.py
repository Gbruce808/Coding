import numpy as np
import pandas as pd


# list1 = [[0,0,0,0,0,0,0,0,0,0],[0,1,2,3,4,5,6,7,8,9],[0,2,4,6,8,10,12,14,16,18],[0,3,6,9,12,15,18,21,24,27]]

# ndarray1 = np.array(list1)

# df = pd.DataFrame(ndarray1)
# df = df.drop(0)
# df = df.drop(0, axis=1)

# series0 = pd.Series(list1[0])
# series1 = pd.Series(list1[1])
# series2 = pd.Series(list1[2])
# print(series0, series1, series2)

#3print(df)

list2 = [['Godfrey', 34], ['Wade' , 30], ['Wyatt', 17]]


df_names = pd.DataFrame(list2, columns=['Name', 'Age'])
df_names.index = range(1, len(df_names) + 1)


print(df_names)