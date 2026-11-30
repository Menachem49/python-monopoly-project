from data import BOARD
from prints import show_player, show_players
from turn import *

def play_game():
    players = []
    create_players(players)
    while True:
        player = get_current_player(players)
        show_player(player)
        dice1, dice2 = role_dice()
        dice = dice1 + dice2
        new_index = get_new_index(player, dice, len(BOARD))
        print(f"Dice: {dice1} + {dice2} = {dice} | Landed on: {BOARD[new_index]["name"]}")
        flag = check_area(player, players, BOARD[new_index])
        if not flag:
            players.remove(player)
        if len(players) == 1:
            print(f"{players[0]["name"]}")
            break
        show_players(players)
        print()
    

if __name__ == "__main__":
    play_game()