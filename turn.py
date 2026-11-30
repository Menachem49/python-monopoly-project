import random

def check_area(current_player: dict, players: list, board: dict) -> bool:
    if board["name"] == "Start" or  board["type"] == "parking":
        return True
    if board["type"] == "property":
        if board["owner"] == current_player["name"]:
            return True
        if board["owner"]:
            current_player["amount"] -= board["rent"] 
            if current_player["amount"] < 0:
                return False
            owner = [p for p in players if p["name"] == board["owner"]][0]
            owner["amount"] += board["rent"]
            return True
        if current_player["amount"] - board["price"] < 0:
            return True
        while True:
            choose = input(f"Buy {board["name"]} for {board["price"]} NIS? [y/n]:").strip().lower()
            if choose == 'n':
                return True
            if choose == 'y':
                current_player["amount"] -= board["price"]
                board["owner"] = current_player["name"]
                return True
           
           
    if board["type"] == "tax":
        current_player["amount"] -= board["amount"]
        return current_player["amount"] >= 0
    
        
    


def create_players(players:list):
    num_of_players = 2
    for i in range(num_of_players):
        name = input(f"Player {i + 1}: Enter your name: ")
        player = {
            "name": name,
            "amount": 1500,
            "index": 0
        }
        players.append(player)

def get_current_player(players: list) -> dict :
    rm_player = players.pop(0)
    players.append(rm_player)
    return rm_player

def role_dice() -> tuple :
    input("Press Enter to roll")
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    return dice1, dice2

def get_new_index(player: dict, dice: int, board_len: int) -> int :
    new_index = player["index"] + dice
    if new_index > board_len - 1:
        player["amount"] += 200
        new_index -= board_len
    player["index"] = new_index
    return new_index


    