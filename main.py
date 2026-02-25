# main.py

from game import determine_winner
from ai import RandomAI, FrequencyAI, MarkovAI

def select_ai():
    print("Choose AI difficulty:")
    print("1 - Random")
    print("2 - Frequency Learning")
    print("3 - Markov Prediction")

    choice = input("Select: ")

    if choice == "2":
        return FrequencyAI()
    elif choice == "3":
        return MarkovAI()
    else:
        return RandomAI()


def main():
    ai = select_ai()
    score = {"player": 0, "ai": 0, "draw": 0}

    while True:
        player_move = input("Enter rock/paper/scissors (or quit): ").lower()

        if player_move == "quit":
            break

        if player_move not in ["rock", "paper", "scissors"]:
            print("Invalid move.")
            continue

        ai_move = ai.choose()

        if hasattr(ai, "update"):
            ai.update(player_move)

        result = determine_winner(player_move, ai_move)

        score[result] += 1

        print(f"AI chose: {ai_move}")
        print(f"Result: {result}")
        print(f"Score: {score}\n")

    print("Final Score:", score)


if __name__ == "__main__":
    main()