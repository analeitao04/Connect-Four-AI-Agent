# Connect Four AI: Algorithm Performance & Game Engine

## About the Project
This project features a fully functional Connect Four game engine built from scratch in Python, integrated with three distinct Artificial Intelligence algorithms: **Minimax (with Alpha-Beta Pruning)**, **Monte Carlo Tree Search (MCTS)**, and **A-Star (A*)**. 

The main objective of this repository is not only to provide a playable opponent but to serve as a simulation environment to test, compare, and visualize the performance, decision-making efficiency, and win rates of different AI approaches in an adversarial state space.

## System Architecture & File Structure
The repository is modularly structured into four main components:

* **Core Game Engine:** * `connectfour.py`: Contains the game logic, board state management, gravity mechanics, and win-condition validations.
* **Artificial Intelligence Models:**
  * `minimax.py`: Implementation of the Minimax algorithm with depth constraints.
  * `mcts.py`: Probabilistic approach using Monte Carlo Tree Search (Selection, Expansion, Simulation, Backpropagation).
  * `astar.py`: Heuristic-based search algorithm adapted for Connect Four.
* **Automated Simulations (AI vs AI):**
  * `minimaxmcts.py`, `minimcts.py`, `astarmcts.py`: Automated arenas where different algorithms battle each other.
  * `vintevezes.py`: A data collection script that runs 20 consecutive matches between MCTS and A* to gather performance metrics.
* **Data Visualization:**
  * `grafico.py`: Uses Matplotlib to plot the collected simulation data, comparing algorithm win rates.

## Key Findings & Data Insights
Through automated testing (`vintevezes.py`), it was proven that MCTS performance scales exponentially with the allocated thinking time. In a 20-match simulation against the A* algorithm:
* At a **1-second** time limit, MCTS won 14 to 6.
* At a **5-second** time limit, MCTS dominated with a **100% win rate (20 to 0)**, demonstrating the power of deep rollouts in late-game scenarios.

## Technologies Used
* **Language:** Python
* **Data Visualization:** Matplotlib
* **Core Concepts:** Game Theory, Tree Traversal, Pathfinding, Statistical AI.

## How to run the project locally
1. Clone this repository.
2. Install the required visualization library: `pip install matplotlib`
3. **To view the performance graph:** Run `python grafico.py` to plot the empirical data comparing MCTS and A* win rates.
