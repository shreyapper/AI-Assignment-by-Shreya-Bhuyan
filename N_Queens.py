def is_safe(board, row, col):
    """Check if placing a queen at (row, col) is safe."""
    for prev_row in range(row):
        prev_col = board[prev_row]
        
        if prev_col == col or abs(prev_col - col) == abs(prev_row - row):
            return False
    return True


def solve(board, row, n, solutions):
    """Try to place queens row by row."""
    if row == n:                      
        solutions.append(board[:])    
        return

    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col          
            solve(board, row + 1, n, solutions)
            board[row] = -1           


def print_board(board):
    n = len(board)
    for row in range(n):
        line = ""
        for col in range(n):
            line += " Q " if board[row] == col else " . "
        print(line)


if __name__ == "__main__":
    n = int(input("Enter the value of N: "))
    solutions = []
    solve([-1] * n, 0, n, solutions)

    print(f"\nTotal solutions for {n}-Queens: {len(solutions)}")
    if solutions:
        print("\nFirst solution:\n")
        print_board(solutions[0])
    else:
        print("No solution exists.")