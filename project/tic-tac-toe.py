board = [" " for _ in range(9)]
def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()
def check_win(player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]              
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False
def check_draw():
    return " " not in board
def play_game():
    current_player = "X"
    while True:
        display_board()
        try:
            move = int(input(f"Player {current_player}, choose a position (1-9): ")) - 1
        except ValueError:
            print("Please enter a number between 1 and 9.")
            continue
        if move < 0 or move > 8:
            print("Invalid position. Try again.")
            continue
        if board[move] != " ":
            print("That spot is taken. Try again.")
            continue

        board[move] = current_player

        if check_win(current_player):
            display_board()
            print(f" Player {current_player} wins!")
            break
        if check_draw():
            display_board()
            print("It's a draw!")
            break

       
        current_player = "O" if current_player == "X" else "X"
play_game()


