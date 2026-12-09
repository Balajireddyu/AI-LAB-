
import random

board = [" "] * 9

def display():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner(player):
    combinations = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in combinations:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

while True:

    display()

    # HUMAN
    position = int(input("Enter your position (1-9): ")) - 1

    if position < 0 or position > 8 or board[position] != " ":
        print("Invalid position!")
        continue

    board[position] = "X"

    if check_winner("X"):
        display()
        print("Human Wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    # COMPUTER
    empty = []

    for i in range(9):
        if board[i] == " ":
            empty.append(i)

    computer_move = random.choice(empty)
    board[computer_move] = "O"

    print("Computer chose position", computer_move + 1)

    if check_winner("O"):
        display()
        print("Computer Wins!")
        break
