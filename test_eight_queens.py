import unittest

from eight_queens import BOARD_SIZE, format_board, solve_n_queens


class EightQueensTests(unittest.TestCase):
    def test_finds_expected_number_of_solutions(self):
        solutions = solve_n_queens()

        self.assertEqual(len(solutions), 92)

    def test_each_solution_has_one_queen_per_row_and_column(self):
        for solution in solve_n_queens():
            self.assertEqual(len(solution), BOARD_SIZE)
            self.assertEqual(len(set(solution)), BOARD_SIZE)

            for row, column in enumerate(solution):
                for other_row in range(row):
                    other_column = solution[other_row]
                    self.assertNotEqual(abs(row - other_row), abs(column - other_column))

    def test_format_board_returns_eight_rows(self):
        board = format_board(solve_n_queens()[0])

        self.assertEqual(len(board.splitlines()), BOARD_SIZE)
        self.assertTrue(all(line.count("Q") == 1 for line in board.splitlines()))

    def test_invalid_board_size(self):
        self.assertEqual(solve_n_queens(0), [])


if __name__ == "__main__":
    unittest.main()
