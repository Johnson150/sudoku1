"""
sudoku_solver.py

Core Sudoku solver using backtracking and constraint checking.

A Sudoku board is represented as a 9x9 list of lists.
Use 0 for empty cells.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


Board = list[list[int]]


@dataclass
class SolverStats:
    """Track how much work the solver performs."""
    backtracks: int = 0
    placements: int = 0


def validate_board(board: Board) -> None:
    """
    Validate the board shape and values.

    Raises:
        ValueError: If the board is not a valid 9x9 Sudoku grid.
    """
    if len(board) != 9 or any(len(row) != 9 for row in board):
        raise ValueError("The Sudoku board must be a 9x9 grid.")

    for row in board:
        for value in row:
            if not isinstance(value, int) or value < 0 or value > 9:
                raise ValueError("Each cell must be an integer from 0 to 9.")

    for row in range(9):
        for col in range(9):
            value = board[row][col]

            if value == 0:
                continue

            board[row][col] = 0

            if not is_valid_move(board, row, col, value):
                board[row][col] = value
                raise ValueError(
                    f"Invalid starting board: duplicate value {value} "
                    f"at row {row + 1}, column {col + 1}."
                )

            board[row][col] = value


def find_empty_cell(board: Board) -> Optional[tuple[int, int]]:
    """
    Find the next empty cell.

    Returns:
        A tuple containing (row, column), or None if the board is complete.
    """
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col

    return None


def is_valid_move(board: Board, row: int, col: int, number: int) -> bool:
    """
    Check whether a number can be placed in a specific cell.

    The move is valid when the number does not already appear in:
    - the same row
    - the same column
    - the same 3x3 subgrid
    """
    if number in board[row]:
        return False

    for current_row in range(9):
        if board[current_row][col] == number:
            return False

    box_start_row = (row // 3) * 3
    box_start_col = (col // 3) * 3

    for current_row in range(box_start_row, box_start_row + 3):
        for current_col in range(box_start_col, box_start_col + 3):
            if board[current_row][current_col] == number:
                return False

    return True


def solve_sudoku(board: Board, stats: Optional[SolverStats] = None) -> bool:
    """
    Solve the Sudoku puzzle using recursive backtracking.

    Args:
        board: A 9x9 Sudoku grid. The grid is modified in place.
        stats: Optional SolverStats object for tracking placements and backtracks.

    Returns:
        True if the board was solved, otherwise False.
    """
    if stats is None:
        stats = SolverStats()

    empty_cell = find_empty_cell(board)

    if empty_cell is None:
        return True

    row, col = empty_cell

    for number in range(1, 10):
        if is_valid_move(board, row, col, number):
            board[row][col] = number
            stats.placements += 1

            if solve_sudoku(board, stats):
                return True

            board[row][col] = 0
            stats.backtracks += 1

    return False


def print_board(board: Board) -> None:
    """Print the Sudoku board in a readable format."""
    for row in range(9):
        if row > 0 and row % 3 == 0:
            print("-" * 21)

        row_values = []

        for col in range(9):
            if col > 0 and col % 3 == 0:
                row_values.append("|")

            row_values.append(str(board[row][col]))

        print(" ".join(row_values))


if __name__ == "__main__":
    sample_board: Board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]

    validate_board(sample_board)

    stats = SolverStats()

    print("Original Sudoku board:")
    print_board(sample_board)

    if solve_sudoku(sample_board, stats):
        print("\nSolved Sudoku board:")
        print_board(sample_board)
        print(f"\nPlacements attempted: {stats.placements}")
        print(f"Backtracking steps: {stats.backtracks}")
    else:
        print("\nNo valid solution exists.")
