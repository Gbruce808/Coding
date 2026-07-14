games = ['Final Fantasy', 'Grand Turismo', 'Tomb Raider', 'Dino Crisis']
state = True

def search(games, state):
    while state == True:
        games_played = games    
        search = input('What game are you looking for?: ')
        if search in games_played:
            print(f'{search} has been played.')
            print(games_played)
            state = False
        else:
            add_searched = input(f'{search} has not been played yet, add to list? y or n: ')
            if add_searched == 'y':
                games_played.append(search)
                print(games_played)
            elif add_searched == 'n':
                print(games_played)
                print('Game not added to the list. Thank you')
                state = False
            else:
                print('invalid entry... You must choose y or n : ')
                state = True

search(games, state)