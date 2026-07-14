class Fish():
    def __init__(self, species, min_weight, max_weight, pref_bait, pref_hook, pref_spot):
        self.species = species
        self.min_weight = min_weight
        self.max_weight = max_weight
        self.pref_bait = pref_bait
        self.pref_hook = pref_hook
        self.pref_spot = pref_spot

    def __str__(self):
        return f"\n Species: {self.species} \n Min Weight: {self.min_weight} \n Max Weight: {self.max_weight} \n Prefered Bait: {self.pref_bait} \n Prefered Hook: {self.pref_hook} \n Prefered Spot: {self.pref_spot}\n"

class Hook:
    def __init__(self, size, strength):
        self.size = size
        self.strength = strength
        self.multipliers = {
            "multi_1" : [],
            "multi_2" : [],
            "multi_3" : []
            }

class Bait:
    def __init__(self, bait_name,):
        self.bait_name = bait_name
        self.multipliers = {
            "multi_1" : [],
            "multi_2" : [],
            "multi_3" : []
            }

class Spot:
    def __init__(self, spot_name):
        self.spot_name = spot_name
        self.multipliers = {
            "multi_1" : [],
            "multi_2" : [],
            "multi_3" : []
            }
        