'''
PLAYER_TURN.PY
_______________________________________________________________________________
This is the player_turn.py file, responsible for tracking the player's inputs
and CPU ships sunk. The player will guess coordinates on their turn in an
attempt to beat the CPU'

Defined Functions:
    def player_turn
_______________________________________________________________________________
'''


#PLAYER TURN FUNCTION
 #Defines the player turn taking in the player_grid and cpu_grid as inputs
 #Formatting in the console
 #Vaidates the player guess using a while not loop
 #Converts guess into row col integers
 #Checks if the player has already guessed this coordinate
 #If player CPU ship health is 0, returns statement to console of sunk ship
def player_turn(player_grid, cpu_grid):
    print()
    print("Your Turn______________________________")
    valid_guess = False
    while not valid_guess:
        guess = input("Enter your guess (e.g., A1): ").strip().upper()
        if len(guess) < 2 or guess[0] not in "ABCDEFGHIJ" or not guess[1:].isdigit():
            print("Invalid input. Please enter a valid coordinate (e.g., A1).")
            continue
        col_str = guess[1:]
        if int(col_str) < 1 or int(col_str) > 10:
            print("Invalid input. Please enter a column number between 1 and 10.")
            continue
        row, col = player_grid.convert_to_indices(guess)
        if not player_grid.record_guess(guess):
            print("You already guess that spot. Try again.")
            continue
        valid_guess = True
        hit = cpu_grid.ships_grid[row][col] != ' '
        cpu_grid.mark_hit_or_miss(guess, hit)
        if hit:
            ship_type = cpu_grid.ships_grid[row][col]
            ship_name = {
                'S': 'Submarine',
                'D': 'Destroyer',
                'A': 'Aircraft Carrier',
                'B': 'Battleship'
            }.get(ship_type, "Unknown Ship")
            print(f"Hit! You hit the CPU's {ship_name}.")
            if cpu_grid.ship_health[ship_type] == 0:
                print(f"You sunk the CPU's {ship_name}!")
        else:
            print("Miss!")

    cpu_grid.display_grid()
