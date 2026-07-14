import random
from deck import deck


def ask_to_play():
    run = True
    while run == True:

        play_game = str(input('Do you want to play? Y - yes or N - no: ').upper())

        if play_game == 'N':
            print('Quitting Game')
            run = False
        elif play_game == 'Y':
            return True
        else:
            print('Invalid choice.')

            
def player_balance(balance):
    print("Your current balance is: R", balance)


def get_bet(balance, bet_amt=0):
    bet_amt = float(input('Enter the amount you would like to bet: '))
    if bet_amt > balance:
        print('You dont ahve that kind of cash, kid.')
        return balance
    else:
        balance -= bet_amt
        print('You have chosen to bet: R',bet_amt, 'Your current balance is now: R', balance)
        return balance, bet_amt
    

def round(balance, bet_amt): 
    while True:
        confirm_round = input('Confirm bet? Y - yes or N - no: ').upper()

        if confirm_round == 'N':
            if ask_to_play():
                continue
            else:
                print("Then why bother? quitting")
                break

        elif confirm_round == 'Y':
            deal_cards(balance, bet_amt)
            break
        else:
            print('Invalid choice.') 
            break

def deal_cards(balance, bet_amt):

    round_deck = list(deck.keys())
    random.shuffle(round_deck)
    
    card1 = round_deck.pop()
    card2 = round_deck.pop()
    cval1 = deck[card1]
    cval2 = deck[card2]
    player_hand = [card1 , card2]

    dealercard1 = round_deck.pop()
    dealercard2 = round_deck.pop()
    dval1 = deck[dealercard1]
    dval2 = deck[dealercard2]
    dealer_hand = [dealercard1, dealercard2]

    print("Your hand: ", player_hand, card1, ' + ', card2, '. Your are currently sitting on ', cval1 + cval2)
    print("Dealer's cards: ", dealercard2, dealer_hand)
    


    