from classes import Spot
from fishobjects import list_of_fish as lf

georgebank_a = Spot("George Bank A")
georgebank_a.multipliers["multi_1"].extend([lf[0], lf[1], lf[3], lf[4], lf[5], lf[6]])
georgebank_a.multipliers["multi_2"].extend([lf[2], lf[8]])
georgebank_a.multipliers["multi_3"].extend([lf[7]])

georgebank_b = Spot("George Bank B")
georgebank_b.multipliers["multi_1"].extend([lf[1], lf[3], lf[4], lf[5], lf[6]])
georgebank_b.multipliers["multi_2"].extend([lf[0], lf[2], lf[7]])
georgebank_b.multipliers["multi_3"].extend([lf[8]])

oom_piet = Spot("Oom Piet")
oom_piet.multipliers["multi_1"].extend([lf[1], lf[7]])
oom_piet.multipliers["multi_2"].extend([lf[2], lf[5], lf[6], lf[8]])
oom_piet.multipliers["multi_3"].extend([lf[0], lf[3], lf[4]])

middelbank = Spot("Middel Bank")
middelbank.multipliers["multi_1"].extend([lf[7]])
middelbank.multipliers["multi_2"].extend([lf[0], lf[5], lf[8]])
middelbank.multipliers["multi_3"].extend([lf[1], lf[2], lf[3], lf[4], lf[6]])

modderspruit = Spot("Modderspruit")
modderspruit.multipliers["multi_1"].extend([lf[7]])
modderspruit.multipliers["multi_2"].extend([lf[2]])
modderspruit.multipliers["multi_3"].extend([lf[0], lf[1], lf[3], lf[4], lf[5], lf[6], lf[8]])

tippers = Spot("Tippers Creek")
tippers.multipliers["multi_1"].extend([lf[0], lf[1], lf[2], lf[7]])
tippers.multipliers["multi_2"].extend([lf[4], lf[5], lf[6], lf[8]])
tippers.multipliers["multi_3"].extend([lf[2]])

amsterdamhoek = Spot("Amsterdamhoek")
amsterdamhoek.multipliers["multi_1"].extend([lf[0], lf[1], lf[2], lf[6], lf[7]])
amsterdamhoek.multipliers["multi_2"].extend([lf[3], lf[4]])
amsterdamhoek.multipliers["multi_3"].extend([lf[8]])

river_mouth = Spot("River Mouth")
river_mouth.multipliers["multi_1"].extend([lf[0], lf[2], lf[3], lf[8]])
river_mouth.multipliers["multi_2"].extend([lf[1], lf[4], lf[6]])
river_mouth.multipliers["multi_3"].extend([lf[5], lf[7]])

thewall = Spot("The Wall")
thewall.multipliers["multi_1"].extend([lf[0], lf[1], lf[2], lf[5], lf[6]])
thewall.multipliers["multi_2"].extend([lf[7]])
thewall.multipliers["multi_3"].extend([lf[3], lf[8]])

spots_list = [georgebank_a, georgebank_b, oom_piet, middelbank, modderspruit, tippers, amsterdamhoek, river_mouth, thewall]