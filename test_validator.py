from solver import is_valid_board

def run_tests():
    # Valid board (4x4)
    valid_board = [
        [1, 2, 3, 4],
        [3, 4, 1, 2],
        [2, 3, 4, 1],
        [4, 1, 2, 3]
    ]

    # Valid board with empty spaces (0)
    valid_board_empty = [
        [1, 2, 0, 4],
        [3, 4, 1, 2],
        [2, 0, 4, 1],
        [4, 1, 2, 3]
    ]

    # Invalid row
    invalid_row_board = [
        [1, 2, 3, 1],  # Duplicate 1 in row
        [3, 4, 1, 2],
        [2, 3, 4, 0],
        [4, 1, 2, 3]
    ]

    # Invalid column
    invalid_col_board = [
        [1, 2, 3, 4],
        [3, 4, 1, 2],
        [1, 3, 4, 0],  # Duplicate 1 in col 0
        [4, 1, 2, 3]
    ]

    # Invalid subgrid
    invalid_subgrid_board = [
        [1, 2, 3, 4],
        [3, 1, 0, 2],  # Duplicate 1 in top-left 2x2 subgrid
        [2, 3, 4, 0],
        [4, 0, 2, 3]
    ]

    tests = [
        ("Valid board", valid_board, True),
        ("Valid board with empty cells", valid_board_empty, True),
        ("Invalid row", invalid_row_board, False),
        ("Invalid column", invalid_col_board, False),
        ("Invalid 3x3/2x2 subgrid", invalid_subgrid_board, False)
    ]

    all_passed = True
    print("Running tests for is_valid_board...")
    for name, board, expected in tests:
        result = is_valid_board(board)
        if result == expected:
            print(f"[PASS] {name}")
        else:
            print(f"[FAIL] {name} - Expected {expected}, got {result}")
            all_passed = False

    if all_passed:
        print("All validation tests passed!")
    else:
        print("Some tests failed.")

if __name__ == "__main__":
    run_tests()
