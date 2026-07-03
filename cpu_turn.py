'''
CPU_TURN.PY
_______________________________________________________________________________
This is the cpu_turn.py file, responsible for calling the CPU's turn afther the
player provides a coordinate guess. This file has 2 main parts, the initial
randomized guess, and a more accurate guess upon hitting a ship. Upon sinking
the ship, the CPU will look at other hits not associated with the ship to
avoid useless guesses around hits.'

Defined Functions:
    def cpu_turn
    def remove_sunk_ship_hits
_______________________________________________________________________________
'''

#IMPORT
 #Imports Python module. Used to randomize CPU target coordinates
import random


#CPU TURN FUNCTION
 #Defines the function with cpu_grid and player_grid inputs
 #Initialize variable lists hit_lists and search_directions dictionary
 #CPU makes a random guess if hit_lists is empty
def cpu_turn(cpu_grid, player_grid):
    print("CPU's Turn_____________________________")
    hits_list = getattr(cpu_turn, "hits_list", [])
    search_directions = getattr(cpu_turn, "search_directions", {})
    guessed_spots = getattr(cpu_turn, "guessed_spots", set())

    if not hits_list:
        while True:
            row, col = random.randint(0, player_grid.grid_size - 1), random.randint(0, player_grid.grid_size - 1)
            if (row, col) not in guessed_spots:
                break
        last_hit = None
    
    
 #If there are hits in the hit_list, continues search coordinates around hits
 #If the last hit has no search directions assigned, initializes and randomizes   
    else:
        last_hit = hits_list[-1]
        if last_hit not in search_directions or not search_directions[last_hit]:
            search_directions[last_hit] = ['up', 'down', 'left', 'right']
            random.shuffle(search_directions[last_hit])


 #CPU integrates over search_directions for each hit in the hit_lists
 #If the guess is within the bounds and not already guessed, break loop
 #If all directions around the hit are called, removes the hit from the list
        while search_directions[last_hit]:
            direction = search_directions[last_hit].pop()
            row, col = {
                'up': (last_hit[0] - 1, last_hit[1]),
                'down': (last_hit[0] + 1, last_hit[1]),
                'left': (last_hit[0], last_hit[1] - 1),
                'right': (last_hit[0], last_hit[1] + 1)
            }[direction]
            if 0 <= row < player_grid.grid_size and 0 <= col < player_grid.grid_size and (row, col) not in guessed_spots:
                break
        else:
            hits_list.pop()
            search_directions.pop(last_hit)
            return cpu_turn(cpu_grid, player_grid)


 #If guessed coordinates are out of bounds or already called, re-runs cpu_turn
    if row < 0 or row >= player_grid.grid_size or col < 0 or col >= player_grid.grid_size or player_grid.hits_grid[row][col] != ' ':
        if hits_list:
            return cpu_turn(cpu_grid, player_grid)
        else:
            row, col = random.randint(0, player_grid.grid_size - 1), random.randint(0, player_grid.grid_size - 1)
            while (row, col) in guessed_spots:
                row, col = random.randint(0, player_grid.grid_size - 1), random.randint(0, player_grid.grid_size - 1)


 #Converts guessed coordinates into a string to print to inform player
 #On a hit or miss, gets the ship information and informs player of results
 #Resets CPU's logic for last hit and search directions on event of a miss
    guess = f"{chr(65 + row)}{col + 1}"
    hit = player_grid.ships_grid[row][col] != ' '
    guessed_spots.add((row, col))
    player_grid.mark_hit_or_miss(guess, hit)

    if hit:
        ship_type = player_grid.ships_grid[row][col]
        ship_name = {'S': 'Submarine', 
                     'D': 'Destroyer', 
                     'A': 'Aircraft Carrier', 
                     'B': 'Battleship'}.get(ship_type, "Unknown Ship")
        print(f"CPU hits at {guess}! CPU hit your {ship_name}.")
        if player_grid.ship_health[ship_type] == 0:
            print(f"CPU sunk your {ship_name}!")
            hits_list = remove_sunk_ship_hits(hits_list, search_directions, player_grid, ship_type)
        else:
            hits_list.append((row, col))
            search_directions[(row, col)] = ['up', 'down', 'left', 'right']
            random.shuffle(search_directions[(row, col)])
    else:
        print(f"CPU misses at {guess}.")
        if last_hit and not search_directions[last_hit]:
            last_hit = None

    cpu_turn.hits_list = hits_list
    cpu_turn.search_directions = search_directions
    cpu_turn.guessed_spots = guessed_spots

    player_grid.display_grid(reveal_ships=True)


#REMOVE SUNK SHIP HITS FUNCTION
 #Function to remove hits from sunken ships to allow CPU to target other ships
 #Checks if cell does not contain sunk ship, hit added to new hit list
 #If cell contains sunk ship, the hit is removed from search_directions
def remove_sunk_ship_hits(hits_list, search_directions, player_grid, ship_type):
    new_hits_list = []
    for hit in hits_list:
        row, col = hit
        if player_grid.ships_grid[row][col] != ship_type:
            new_hits_list.append(hit)
        else:
            search_directions.pop(hit, None)
    return new_hits_list

