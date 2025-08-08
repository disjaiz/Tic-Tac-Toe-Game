import random

print("\n----------------WELCOME to TIC TAC TOE game---------------")

options_to_choose = [1,2,3,4,5,6,7,8,9]
matrix = [[1,2,3], [4,5,6] , [7,8,9]]
row = 3
col = 3

# =======================================================================================
def board_maker():
    for i in range(row):
        print("\n+---+---+---+")
        print("| " , end="")

        for j in range(col):
            print(matrix[i][j] , "|", end=" ")
    print("\n+---+---+---+")

# =========================================================================================
def spot_picker(spot, replace_with):
    if spot == 0:
        matrix[0][0] = replace_with
    elif spot == 1:
        matrix[0][1] = replace_with
    elif spot == 2:
        matrix[0][2] = replace_with

    elif spot == 3:
        matrix[1][0]= replace_with
    elif spot == 4:
        matrix[1][1] = replace_with
    elif spot == 5:
        matrix[1][2] = replace_with

    elif spot == 6:
        matrix[2][0] = replace_with
    elif spot == 7:
        matrix[2][1] = replace_with
    elif spot == 8:
        matrix[2][2] = replace_with

# ========================================================================================
def winner_picker(matrix):
    winner = "none"
    if matrix[0][0] == "X"  and matrix[0][1] == "X" and matrix[0][2] == "X" :
        winner = "user"
        return winner
    if matrix[1][0] == "X" and matrix[1][1]== "X"  and matrix[1][2]== "X" :
        winner = "user"
        return winner
    if matrix[2][0] == "X" and matrix[2][1]== "X"  and matrix[2][2]== "X" :
        winner = "user"
        return winner

    if matrix[0][0] == "X"  and matrix[1][0] == "X" and matrix[2][0] == "X" :
        winner = "user"
        return winner
    if matrix[0][1] == "X" and matrix[1][1]== "X"  and matrix[2][1]== "X" :
        winner = "user"
        return winner
    if matrix[0][2] == "X" and matrix[1][2]== "X"  and matrix[2][2]== "X" :
        winner = "user"
        return winner
    if matrix[0][0] == "X" and matrix[1][1]== "X"  and matrix[2][2]== "X" :
        winner = "user"
        return winner
    if matrix[0][2] == "X" and matrix[1][1]== "X"  and matrix[2][0]== "X" :
        winner = "user"
        return winner

    # computer
    if matrix[0][0] == "O"  and matrix[0][1] == "O" and matrix[0][2] == "O" :
        winner = "computer"
        return winner
    if matrix[1][0] == "O" and matrix[1][1]== "O"  and matrix[1][2]== "O" :
        winner = "computer"
        return winner
    if matrix[2][0] == "O" and matrix[2][1]== "O"  and matrix[2][2]== "O" :
        winner = "computer"
        return winner

    if matrix[0][0] == "O"  and matrix[1][0] == "O" and matrix[2][0] == "O" :
        winner = "computer"
        return winner
    if matrix[0][1] == "O" and matrix[1][1]== "O"  and matrix[2][1]== "O" :
        winner = "computer"
        return winner
    if matrix[0][2] == "O" and matrix[1][2]== "O"  and matrix[2][2]== "O" :
        winner = "computer"
        return winner
    if matrix[0][0] == "O" and matrix[1][1]== "O"  and matrix[2][2]== "O" :
        winner = "computer"
        return winner
    if matrix[0][2] == "O" and matrix[1][1]== "O"  and matrix[2][0]== "O" :
        winner = "computer"
        return winner
    
# =========================================================================================
game_on = True
print('You have to mark your move with "X".\n')

while game_on:

    # user's turn    
    user_spot = int(input("\nPick any number between 0-9: "))
    options_to_choose.remove(user_spot)

    user_spot -=1
    spot_picker(user_spot, "X")
    board_maker()

    result = winner_picker(matrix)
    if result == "user":
        print(f"\n\n{result.capitalize()} is the Winner. \n")
        break
    print("=X===================================================X=")

    # Computer's turn
    print("\nComputer's turn...")
    comp_spot = int(random.choice(options_to_choose))
    options_to_choose.remove( comp_spot)
    print("Computer picked: " ,comp_spot)

    comp_spot -=1
    spot_picker(comp_spot, "O")


    result = winner_picker(matrix)
    if result == "computer":
        print(f"\n\n{result.capitalize()} is the Winner. ")
        break
    board_maker()
    















