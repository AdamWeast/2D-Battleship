Battleship Game Project
CS-521
Adam Cebulski

---

Project Summary

Battleship is a text-based implementation of the classic Battleship game where a player competes against a CPU opponent. The objective is to sink all of the opponent's ships by guessing their coordinates on a grid.

Key Features

- Setup and Gameplay:
  - The game initializes player and CPU grids.
  - Players and the CPU take turns guessing the coordinates of the opponent's ships.
  - Hits and misses are marked on the grid.

- Game Components:
  - main_start.py: Main script to start the game.
  - game_state.py: Manages the game state, including ship placement and hit/miss tracking.
  - player_turn.py: Handles player inputs and updates the game grid.
  - cpu_turn.py: Handles CPU logic for randomly guessing coordinates, and improving accuracy when a hit is made.
  - tests.py: Contains unit tests to ensure the game functions correctly.
  - ship_patterns.txt: File with predefined ship placement patterns.

How to Run the Game

1. Download the Files:
   - Ensure you have all the necessary files in the same directory:
     - main_start.py
     - game_state.py
     - player_turn.py
     - cpu_turn.py
     - tests.py
     - ship_patterns.txt

2. Run the Game:
   - Open a terminal or command prompt.
   - Navigate to the directory containing the game files.
   - Execute the following command to start the game:
     python main_start.py
   - Follow the on-screen instructions to play the game.
   - If you are using SPYDER, you can open up the main_start.py file and hit the green arrow play button instead.

3. Run the Unit Tests:
   - To ensure the game functions correctly, you can run the unit tests.
   - Execute the following command:
     python tests.py
   - The tests will validate the functionality of key components of the game.
   - If you are using SPYDER, you can open up the test.py file and hit the green arrow play button instead.
   - Be sure to read the output provided by the console, either "Ok" or "Failure" with error will appear.

Game Instructions

- Objective:
  - Sink all of the CPU's ships before the CPU sinks yours.

- Gameplay:
  - At the start, choose a ship placement pattern from the provided options.
  - Take turns guessing the coordinates.
  - The coordinates must be valid coordinates between A and J values 1 through 10.
  - There is no save game feature, so leaving the game will force you to begin again.


