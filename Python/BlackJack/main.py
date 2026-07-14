from g_function import ask_to_play, player_balance, get_bet, round

def main():
    balance = 1000

    if ask_to_play():
        player_balance(balance)
        balance = get_bet(balance, 0)
        round(balance)

main()