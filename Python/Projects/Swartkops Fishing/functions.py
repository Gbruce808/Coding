class Timer():
    def __init__(self, init_time=720):
        self.remaining_time = int(init_time)
        self.action_time_costs = {
            "change_spot":30,
            "change_hook":10,
            "change_bait":5,
            "cast": 1,
            "fish_fight": 0
        }

    
