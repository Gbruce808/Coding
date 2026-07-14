from classes import Hook
from fishobjects import list_of_fish as lf


size_1 = Hook("1", 2 )
size_1.multipliers["multi_1"].extend([lf[0], lf[7]])
size_1.multipliers["multi_2"].extend([lf[6], lf[8]]) 
size_1.multipliers["multi_3"].extend([lf[3]])


size_1_0 = Hook("1/0", 4)
size_1_0.multipliers["multi_1"].extend([lf[1], lf[4], lf[5], lf[7]])
size_1_0.multipliers["multi_2"].extend([lf[2], lf[6]])
size_1_0.multipliers["multi_3"].extend([lf[0], lf[3], lf[8]])

size_2_0 = Hook("2/0", 8)
size_2_0.multipliers["multi_1"].extend([lf[4], lf[5], lf[7]])
size_2_0.multipliers["multi_2"].extend([lf[1], lf[3]])
size_2_0.multipliers["multi_3"].extend([lf[0], lf[2], lf[6], lf[8]])

size_3_0 = Hook("3/0", 15)
size_3_0.multipliers["multi_1"].extend([lf[3]])
size_3_0.multipliers["multi_2"].extend([lf[0], lf[1], lf[4], lf[5], lf[6], lf[7]])
size_3_0.multipliers["multi_3"].extend([lf[2], lf[8]])

size_4_0 = Hook("4/0", 25)
size_4_0.multipliers["multi_1"].extend([lf[1], lf[6]])
size_4_0.multipliers["multi_2"].extend([lf[5]])
size_4_0.multipliers["multi_3"].extend([lf[1], lf[2], lf[4], lf[7], lf[8]])

size_5_0 = Hook("5/0", 30)
size_5_0.multipliers["multi_1"].extend([lf[6]])
size_5_0.multipliers["multi_2"].extend([lf[2], lf[4], lf[0]])
size_5_0.multipliers["multi_3"].extend([lf[1], lf[5], lf[7], lf[8]])

size_6_0 = Hook("6/0", 40)
size_6_0.multipliers["multi_1"].extend([lf[4]])
size_6_0.multipliers["multi_2"].extend([lf[1], lf[5], lf[7], lf[8]])
size_6_0.multipliers["multi_3"].extend([])

size_7_0 = Hook("7/0", 60)
size_7_0.multipliers["multi_1"].extend([lf[1], lf[5], lf[7]])
size_7_0.multipliers["multi_2"].extend([lf[8]])
size_7_0.multipliers["multi_3"].extend([])

size_8_0 = Hook("8/0", 80)
size_8_0.multipliers["multi_1"].extend([lf[1], lf[7], lf[8]])
size_8_0.multipliers["multi_2"].extend([])
size_8_0.multipliers["multi_3"].extend([])

hooks_dict = {
    "1" : size_1,
    "1/0" : size_1_0,
    "2/0" : size_2_0,
    "3/0" : size_3_0,
    "4/0" : size_4_0,
    "5/0" : size_5_0,
    "6/0" : size_6_0,
    "7/0" : size_7_0,
    "8/0" : size_8_0
}
