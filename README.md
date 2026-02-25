# Rock-Paper-Scissors with Adaptive AI

A command-line Rock-Paper-Scissors game implemented in Python featuring multiple AI strategies with increasing intelligence.

This project demonstrates:

- Object-Oriented Design
- Strategy Pattern
- Frequency-based prediction
- First-order Markov Chain modeling
- Modular architecture


## Features

1. Random AI
- Chooses moves uniformly at random.
- Serves as a baseline opponent.

2. Frequency-Based AI
- Tracks the player's move history.
- Identifies the most frequently played move.
- Selects the optimal counter move.

3. Markov Chain AI
- Implements a first-order Markov model.
- Tracks transition probabilities between moves.
- Predicts the next move based on the previous move.
- Plays the counter to the predicted move.


## Project Structure

rock-paper-scissors-ai/
│
├── main.py        # Game loop and user interaction
├── ai.py          # AI strategy implementations
├── game.py        # Core game logic
├── README.md
└── requirements.txt


## How the Markov AI Works

The Markov AI builds a transition model of the form:

P(next_move | current_move)

For example, if a player frequently plays:

rock → paper
paper → scissors
scissors → rock

The AI learns these transition frequencies and predicts the next move based on the previous move.

This is a first-order Markov process, meaning it only considers the immediately preceding move.


## How to Run

Requirements:
- Python 3.8 or higher

Run the game:

python main.py

To exit the game, type:

quit


## Concepts Demonstrated

- Game state modeling
- Strategy pattern implementation
- Frequency analysis
- Markov chains
- Modular code structure
- Basic probabilistic prediction


## Future Improvements

- Second-order Markov model
- Reinforcement learning agent
- Persistent learning across sessions
- GUI version (Pygame or Tkinter)
- Web version (Flask with frontend)
- Performance analytics and win-rate visualization


## License

MIT License (or your preferred license)