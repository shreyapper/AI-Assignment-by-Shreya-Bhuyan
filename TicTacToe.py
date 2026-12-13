WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),   
             (0, 3, 6), (1, 4, 7), (2, 5, 8),   
             (0, 4, 8), (2, 4, 6)]              

HUMAN, COMPUTER = "X", "O"


def show(board):
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i + 3]))
        if i < 6:
            print("---+---+---")
    print()


def get_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None


def minimax(board, computer_turn):
    """Returns +1 if Computer wins, -1 if human wins, 0 for draw."""
    winner = get_winner(board)
    if winner == COMPUTER:
        return 1
    if winner == HUMAN:
        return -1
    if " " not in board:
        return 0

    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = COMPUTER if computer_turn else HUMAN
            scores.append(minimax(board, not computer_turn))
            board[i] = " "                      

    return max(scores) if computer_turn else min(scores)


def best_move(board):
    best_score, move = -2, None
    for i in range(9):
        if board[i] == " ":
            board[i] = COMPUTER
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move


def play():
    board = [" "] * 9
    print("You are X, Computer is O. Enter a position 1-9:")
    print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9")

    while True:
        
        try:
            pos = int(input("\nYour move (1-9): ")) - 1
        except ValueError:
            print("Please enter a number.")
            continue
        if pos not in range(9) or board[pos] != " ":
            print("Invalid move, try again.")
            continue
        board[pos] = HUMAN
        show(board)

        if get_winner(board) == HUMAN:
            print("You win!")
            break
        if " " not in board:
            print("It's a draw!")
            break

        
        print("Computer is thinking...")
        board[best_move(board)] = COMPUTER
        show(board)

        if get_winner(board) == COMPUTER:
            print("Computer wins!")
            break
        if " " not in board:
            print("It's a draw!")
            break


if __name__ == "__main__":
    play()