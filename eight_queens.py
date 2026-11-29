"""Solve the 8 Queens problem using backtracking."""


BOARD_SIZE = 8


def solve_n_queens(board_size: int = BOARD_SIZE) -> list[list[int]]:
    """Return all solutions as lists of column positions indexed by row."""
    if board_size < 1:
        return []

    solutions: list[list[int]] = []
    columns: set[int] = set()
    descending_diagonals: set[int] = set()
    ascending_diagonals: set[int] = set()
    current_solution: list[int] = []

    def backtrack(row: int) -> None:
        if row == board_size:
            solutions.append(current_solution.copy())
            return

        for column in range(board_size):
            descending_diagonal = row - column
            ascending_diagonal = row + column

            if (
                column in columns
                or descending_diagonal in descending_diagonals
                or ascending_diagonal in ascending_diagonals
            ):
                continue

            columns.add(column)
            descending_diagonals.add(descending_diagonal)
            ascending_diagonals.add(ascending_diagonal)
            current_solution.append(column)

            backtrack(row + 1)

            current_solution.pop()
            ascending_diagonals.remove(ascending_diagonal)
            descending_diagonals.remove(descending_diagonal)
            columns.remove(column)

    backtrack(0)
    return solutions


def format_board(solution: list[int]) -> str:
    """Format a solution as an 8-by-8 text board."""
    board_size = len(solution)
    return "\n".join(
        " ".join("Q" if column == queen_column else "." for column in range(board_size))
        for queen_column in solution
    )


if __name__ == "__main__":
    solutions = solve_n_queens()
    print(f"Found {len(solutions)} solutions.")
    print("\nOne solution:\n")
    print(format_board(solutions[0]))
