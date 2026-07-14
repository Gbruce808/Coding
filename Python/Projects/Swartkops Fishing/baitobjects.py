from classes import Bait
from fishobjects import list_of_fish as lf

sandprawn = Bait("Sand Prawn")
sandprawn.multipliers["multi_1"].extend([lf[1], lf[2], lf[5], lf[8]])
sandprawn.multipliers["multi_2"].extend([lf[0], lf[3], lf[4]])
sandprawn.multipliers["multi_3"].extend([lf[6]])

mudprawn = Bait('Mud Prawn')
mudprawn.multipliers["multi_1"].extend([lf[1], lf[2], lf[4], lf[5], lf[8]])
mudprawn.multipliers["multi_2"].extend([lf[0], lf[3]])
mudprawn.multipliers["multi_3"].extend([lf[6]])


razorclam = Bait('Razor Clam')
razorclam.multipliers["multi_1"].extend([lf[4], lf[6]])
razorclam.multipliers["multi_2"].extend([lf[0], lf[1], lf[2], lf[8]])
razorclam.multipliers["multi_3"].extend([lf[3]])

bloodworm = Bait("Blood Worm")
bloodworm.multipliers["multi_1"].extend([lf[6], lf[7]])
bloodworm.multipliers["multi_2"].extend([lf[3], lf[4], lf[8]])
bloodworm.multipliers["multi_3"].extend([lf[0], lf[1], lf[2]])

tapeworm = Bait('Tape Worm')
tapeworm.multipliers["multi_1"].extend([lf[1], lf[5], lf[8]])
tapeworm.multipliers["multi_2"].extend([lf[0], lf[3], lf[4], lf[6]])
tapeworm.multipliers["multi_3"].extend([lf[2]])


moonshineworm = Bait('Moonshine Worm')
moonshineworm.multipliers["multi_1"].extend([lf[7]])
moonshineworm.multipliers["multi_2"].extend([lf[0], lf[1], lf[6], lf[8]])
moonshineworm.multipliers["multi_3"].extend([lf[2], lf[3]])

acornworm = Bait('Acorn Worm')
acornworm.multipliers["multi_1"].extend([lf[1]])
acornworm.multipliers["multi_2"].extend([lf[2], lf[3], lf[8]])
acornworm.multipliers["multi_3"].extend([lf[0]])


pilchard = Bait("Pilchards")
pilchard.multipliers["multi_1"].extend([lf[0], lf[3], lf[4], lf[5], lf[6]])
pilchard.multipliers["multi_2"].extend([lf[1]])
pilchard.multipliers["multi_3"].extend([lf[7], lf[8]])

mullet_live = Bait("Live Mullet")
mullet_live.multipliers["multi_1"].extend([lf[4]])
mullet_live.multipliers["multi_2"].extend([lf[1], lf[6]])
mullet_live.multipliers["multi_3"].extend([lf[5], lf[7]])
