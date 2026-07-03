'''
GAME_STATE.PY
_______________________________________________________________________________
This is the game_state.py file, responsible for setting up the player and cpu
ship grids, recieving input from the ship_patterns.txt file, and checking for 
a winner based on winning conditions.

Defined Classes: 
    class GameGRID
    
Defined Functions:
    def __init__
    def convert_to_indicies
    def place_ships
    def mark_hit_or_miss
    def record_guess
    def display_grid
    def __calculate_reamaining_ships
    def get_remaining_ships
    def has_ships_remaining
    def setup_game
    def check_winner
_______________________________________________________________________________
'''
#IMPORT
 #Imports Python module. Used to randomize CPU target coordinates
import random


#GAME GRID
 #Define the class of the Game Grid and grid setup
class GameGrid:
 
    
#INITILIZE FUNCTION
 #Setup function for the GameGrid class to display grid in console
 #Sets a grid variable to size 10 for both the ship grid and hit grid
 #The outer list creates the rows, and the inner list creates the columns
 #Initializes the health of each ship mapping ship name to health value
 #An empty list to track coordinates guessed by the player and CPU
 #Total number of ships in the game to track winning and losing states
    def __init__(self):
        #
        self.grid_size = 10 
        self.ships_grid = [[' ' for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        self.hits_grid = [[' ' for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        self.ship_health = {'S': 0, 'D': 0, 'A': 0, 'B':0}
        self.guessed_coords = set()
        self.__total_ships = 4
        
        
#CONVERT TO INDICIES FUNCTION
 #Uses "self" from class and "coord" which is a string A1, B2, etc
 #Dictionary to map letters to their respective index numbers 0 to 9
 #Get the first character in string coord and uses it as key to find value 
 #Get substring from 2nd character in coord, convert to int, minus 1 for index
 #Returns row and col as integers for coord
    def convert_to_indices(self, coord):
        row_mapping = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9}
        row = row_mapping[coord[0].upper()]
        col = int(coord[1:]) - 1
        return row, col


#PLACE SHIP FUNCTION
 #Function takes GameGrid self, string ship type, and list coordinates
 #Loops through each coordinate in the coordinates list
 #Converts the coord string into row and col from CONVERT TO INDICIES FUNCTION
 #If statement to check if row or col is greater than grid size 10
 #If true, raise a ValueError with print statement if ship is outside grid
 #Places 1st character of ship type at coordinates recieved from text file
 #Gets ship type and length of coordinates for ship health
    def place_ship(self, ship_type, coordinates):
        for coord in coordinates:
            row, col = self.convert_to_indices(coord)
            if row >= self.grid_size or col >= self.grid_size:
                raise ValueError("Ship placement out of grid boundaries.")
            self.ships_grid[row][col] = ship_type[0]
        self.ship_health[ship_type[0]] += len(coordinates)  

        
#MARK HIT OR MISS FUNCTION
 #Defines a function with coord, hit, and self refference parameters
 #Calls CONVERT TO INDICIES FUNCTION to convert player coordinates to row col
 #Checks if "Hit" parameter = TRUE
 #TRUE: Returns ship name, marks X on grid at coord, decreases ship health by 1
 #FALSE: Updates grid coordinate to be marked O for miss
    def mark_hit_or_miss(self, coord, hit):
        row, col = self.convert_to_indices(coord)
        if hit:
            ship_type = self.ships_grid[row][col]
            self.hits_grid[row][col] = 'X'
            self.ship_health[ship_type] -= 1
        else:
            self.hits_grid[row][col] = 'O'
            
          
#RECORD GUESS FUNCTION
 #Defines a function with self refference and coord parameters
 #If coord (guess) is in guessed_coords set, return FALSE for already guessed 
 #If coord (guess) not in guessed_coords set, return TRUE and update set          
    def record_guess(self, coord):
        if coord in self.guessed_coords: 
            return False
        self.guessed_coords.add(coord)
        return True
            

#DISPLAY GRID FUNCTION
 #A function which takes self and a default FALSE boolean as parameters
 #Each column in the grid is numbered 1 through 10 for the grid size as string
 #Prints the grid to the console using special characters as gridlines
 #Creates an enumerate object with pairs of (index, row) and creates empty list
 #Iterate each column in row check if cell is not empty (contains X or O)
 #TRUE: Appends the character from hit_grid to display_row
 #FALSE: If reveal ships is TRUE, display ships_grid to display_row
 #FALSE: Display empty cell ' ' for display_row
 #Print the letters of each row aligned with each grid row
    def display_grid(self, reveal_ships=False):
        print('   ' + '   '.join(str(i) for i in range(1, self.grid_size + 1)))
        print('  ' + '+---' * self.grid_size + '+')
        for idx, row in enumerate(self.hits_grid):
            display_row = []
            for col in range(self.grid_size):
                if self.hits_grid[idx][col] != ' ':
                    display_row.append(self.hits_grid[idx][col])
                elif reveal_ships:
                    display_row.append(self.ships_grid[idx][col])
                else:
                    display_row.append(' ')
            print(chr(ord('A') + idx) + ' | ' + ' | '.join(display_row) + ' |')
            print('  ' + '+---' * self.grid_size + '+')           
            
            
#CALCULATE REMAINING SHIPS FUNCTION (PRIVATE METHOD)
 #Return health of each ship with health greater than 0
 #Counts the number or sum of ships with health greater than 0          
    def __calculate_remaining_ships(self):
        """Calculate the number of ships remaining based on their health."""
        return sum(health > 0 for health in self.ship_health.values())


#GET REMAINING SHIPS FUNCTION (PUBLIC METHOD)
 #Returns the number of remaining ships
    def get_remaining_ships(self):
        """Return the number of ships remaining."""
        return self.__calculate_remaining_ships()


#HAS SHIPS REMAINING FUNCTION (PUBLIC METHOD)
 #Returns number of ships remaining greater than 0
    def has_ships_remaining(self):
        """Check if there are any ships remaining."""
        return self.get_remaining_ships() > 0


#REPR FUNCTION
 #Provides string representation of GameGrid object class
    def __repr__(self):
        return f"GameGrid(size={self.grid_size})"


#LEN FUNCTION
 #Uses len() to get the number of remaining ships
    def __len__(self):
        return self.get_remaining_ships()

     
'''
SETUP GAME_____________________________________________________________________
Gets a text file of the preset ship coordinates the player and CPU can select.
Defined Functions:
    def setup_game
'''


#SETUP GAME FUNCTION
 #Creates game grid instances for both the player and CPU, and empty dictionary
 #Starts a try block to handle potential exceptions during the reading process
 #Opens the .txt file as read only, sets current id and pattern list
 #Initializes current_id and pattern list variables
 #Iterate through each line in the file, check if the line is empty
 #Reset pattern to empty list for next pattern
def setup_game():
    player_grid = GameGrid()
    cpu_grid = GameGrid()
    ship_patterns = {}

    try:
        with open('ship_patterns.txt', 'r') as file:
            current_id = None
            pattern = []
            for line in file:
                if line.strip() == "":
                    if current_id and pattern:
                        if current_id in ship_patterns:
                            ship_patterns[current_id].append(pattern)
                        else:
                            ship_patterns[current_id] = [pattern]
                        pattern = []
                        
 #For non-empty lines, remove white space and split into list of strings
 #Now extract information from each string index as seperate variables
 #If current_id = null, set current ID to pattern_id
 #If the pattern_id changes, of pattern_id does not equal current_id
 #Checks if the current_id exists within the ship_patterns
 #TRUE: Append the current pattern list
 #FALSE: Create new entry with current pattern, and update current_id
 #Reset pattern list                       
                else:
                    ship_info = line.strip().split()
                    pattern_id = ship_info[0]
                    ship_type = ship_info[1]
                    coordinates = ship_info[2:]
                    if current_id is None:
                        current_id = pattern_id
                    if pattern_id != current_id:
                        if current_id and pattern:
                            if current_id in ship_patterns:
                                ship_patterns[current_id].append(pattern)
                            else:
                                ship_patterns[current_id] = [pattern]
                        current_id = pattern_id
                        pattern = []
                    pattern.append((ship_type, coordinates))
    
            if current_id and pattern:
                if current_id in ship_patterns:
                    ship_patterns[current_id].append(pattern)
                else:
                    ship_patterns[current_id] = [pattern]
                    
                    
 #On error type FileNotFound, print screen error
 #On sucess, print screen sucess          
    except FileNotFoundError:
        print("Error: ship_patterns.txt file not found.")
    else:
        print("Ship patterns loaded sucessfully.")
        
        
 #Display the available ship patterns to the player
    print()
    for pattern_id in ship_patterns:
        print()
        print(f"Pattern ID: {pattern_id}")    
        for ship in ship_patterns[pattern_id][0]:
            ship_type = ship[0]
            coordinates = ' '.join(ship[1])
            print(f"  {ship_type}: {coordinates}")

 #Player selects ship pattern to use for the game   
    print()
    selected_pattern_id = input("Welcome to Battleship! Please select your fleet Pattern ID from the list above: ").strip().upper()  
    while selected_pattern_id not in ship_patterns:
        selected_pattern_id = input("Invalid fleet Pattern ID. Enter a valid fleet setup: ").strip()
    player_pattern = ship_patterns[selected_pattern_id][0]   

 #Randomly select a different pattern for the CPU
    cpu_pattern_id = random.choice(list(ship_patterns.keys()))
    while cpu_pattern_id == selected_pattern_id:
        cpu_pattern_id = random.choice(list(ship_patterns.keys()))
    cpu_pattern = ship_patterns[cpu_pattern_id][0]

 #Place ships on the player's grid using the selected pattern
    for ship_type, ship_coordinates in player_pattern:
        player_grid.place_ship(ship_type, ship_coordinates)

 #Place ships on the CPU's grid using the selected pattern
    for ship_type, ship_coordinates in cpu_pattern:
        cpu_grid.place_ship(ship_type, ship_coordinates)

    return player_grid, cpu_grid


'''
CHECK WINNER___________________________________________________________________
Function to check if there is a winner by counting the number of ships for the
player and cpu.

Defined Functions:
    def check_winner
'''


#CHECK WINNER
 #Defines the winning condition by checking player or cpu ship counts
def check_winner(player_grid, cpu_grid):
    if not player_grid.has_ships_remaining():
        print("CPU wins!")
        return True
    if not cpu_grid.has_ships_remaining():
        print("You win!")
        return True
    return False

             
   