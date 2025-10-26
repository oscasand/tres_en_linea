import unittest
from src.game import Game

class TestGame(unittest.TestCase):

    def setUp(self):
        self.game = Game()

    def test_start_game(self):
        self.game.start_game()
        self.assertEqual(self.game.current_player, 'X')
        self.assertEqual(self.game.board, [['', '', ''], ['', '', ''], ['', '', '']])

    def test_make_move(self):
        self.game.start_game()
        self.game.make_move(0, 0)
        self.assertEqual(self.game.board[0][0], 'X')
        self.assertEqual(self.game.current_player, 'O')

    def test_check_winner(self):
        self.game.start_game()
        self.game.make_move(0, 0)
        self.game.make_move(1, 0)
        self.game.make_move(0, 1)
        self.game.make_move(1, 1)
        self.game.make_move(0, 2)
        winner = self.game.check_winner()
        self.assertEqual(winner, 'X')

if __name__ == '__main__':
    unittest.main()