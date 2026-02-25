# game.py

MOVES = ["rock", "paper", "scissors"]

def determine_winner(player, ai):
    if player == ai:
        return "draw"
    
    wins = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if wins[player] == ai:
        return "player"
    else:
        return "ai"