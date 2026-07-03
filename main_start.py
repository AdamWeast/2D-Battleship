'''
MAIN_START.PY
_______________________________________________________________________________
This is the main_start.py file, which is the primary module for executing the 
program.

The following modules and text files must exist within the same directory as 
the main_start.py file in order for the program to function correctly:
    game_state.py
    player_turn.py
    cpu_turn.py
    tests.py
    ship_patterns.txt
    
The tests.py file is not required to run the program, but requires to be in 
the same directory as the game_state.py file. The README.txt file should also 
be included in the directory but is not required to run the program.

Defined Functions: 
    def main()
_______________________________________________________________________________
'''

#IMPORT
 #From game_state module, imports setup_game and check_winner functions
 #From player_turn module, imports player_turn function
 #From cpu_turn module, imports cpu_turn function
from game_state import setup_game, check_winner                                
from player_turn import player_turn                                            
from cpu_turn import cpu_turn                                                  


#MAIN FUNCTION
 #Defines the main function as the entry point to the game
 #Returns the player_grid output as player, and cpu_grid as cpu
def main():
    player, cpu = setup_game()
    
    
#GAME LOOP
 #A while loop keeps the game running until a winner is found
 #Calls the player_turn and cpu_turn functions respectively
 #Check each turn for a winner by calling check_winner function
    while True:
        player_turn(player, cpu)
        if check_winner(player,cpu):
            break         
        cpu_turn(cpu, player)
        if check_winner(player, cpu):
            break


#INITIALIZATION
if __name__=="__main__":
    main()