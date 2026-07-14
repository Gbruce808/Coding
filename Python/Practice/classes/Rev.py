# Create class
class Card:
    def __init__(self, id, clan_name):
        self.id = id
        self.clan_name = clan_name

    def getClanName(self):
        return self.clan_name
        
    
class GreyClan(Card):
    def __init__(self, id):
        super().__init__(id, "Grey Clan")




# Create Object

card1 = GreyClan("gc01")


# Accessing the clan name 
print(card1.id)          # gc01
print(card1.clan_name)   # Grey
print(card1.getClanName())  # Grey