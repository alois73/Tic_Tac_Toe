board = [["_"] * 3 for _ in range(3)]

def show_board():
    for i in board:
        print(' '.join(i))

def check(player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or all(board[j][i] == player for j in range(3)):
            return True
        if all(board[i][i] == player for i in range(3)) or all(board[i][2-i] == player for i in range(3)):
            return True
    return False

player = 'X'
        
for turn in range(9):
    show_board()
    row = int(input("Enter row: ")) -1 
    col = int(input("Enter column: ")) -1

    if board[row][col] != "_":
        print("Spot is taken")
        continue

    board[row][col] = player

    if check(player):
        show_board()
        print(f"player {player} wins")
        break

    player = "O" if player == "X" else "X"
else:
    show_board()
    print("Draw")