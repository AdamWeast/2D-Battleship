'''
TESTS.PY
_______________________________________________________________________________
This is the tests.py file, responsible for debugging and checks to validate 
working functions.

Defined Classes:
    TestGameGrid
    
Defined Functions:
    def setUP
    def test_place_ship
    def test_mark_hit_or_miss
    def test_repr
    def test_len
_______________________________________________________________________________
'''


import unittest
from game_state import GameGrid

class TestGameGrid(unittest.TestCase):

    
#SETUP FUNCTION
 #Setup of a new GameGrid instance for each test 
    def setUp(self):
        self.grid = GameGrid()


#TEST PLACE SHIP FUNCTION
 #Test placement of ship on grid
    def test_place_ship(self):
        self.grid.place_ship('S', ['A1', 'A2'])
        self.assertEqual(self.grid.ships_grid[0][0], 'S')
        self.assertEqual(self.grid.ships_grid[0][1], 'S')


#TEST MARK HIT OR MISS FUNCTION
 #Test marking hits and misses on grid
    def test_mark_hit_or_miss(self):
        self.grid.place_ship('S', ['A1', 'A2'])
        self.grid.mark_hit_or_miss('A1', True)
        self.assertEqual(self.grid.hits_grid[0][0], 'X')
        self.grid.mark_hit_or_miss('B1', False)
        self.assertEqual(self.grid.hits_grid[1][0], 'O')


#TEST REPR FUNCTION
 #Test function for proper string representation 
    def test_repr(self):
        expected_repr = "GameGrid(size=10)"
        self.assertEqual(repr(self.grid), expected_repr)


#TEST LEN FUNCTION
 #Test method to count number of ships remaining, use 1 ship and all hits
    def test_len(self):
        self.grid.place_ship('S', ['A1', 'A2'])
        self.assertEqual(len(self.grid), 1)
        self.grid.mark_hit_or_miss('A1', True)
        self.grid.mark_hit_or_miss('A2', True)
        self.assertEqual(len(self.grid), 0)

if __name__ == '__main__':
    unittest.main()


