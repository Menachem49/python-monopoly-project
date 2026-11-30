def show_player(player: dict):
   print(f"{player["name"]}'s turn | Balance: {player["amount"]} NIS")
   
def show_players(players: list):
    print("Balances: ",end='')
    for player in players:
        print(f"{player["name"]} {player["amount"]} NIS | ", end='')
    print()