import numpy as np

dim = 5
slots = dim * dim  

print(f"{slots} moves remaining.")

BOT0 = 0
BOT1 = 1

# game state: -1 means empty
M = -1 * np.ones((dim, dim), dtype=int)

player_1_move = None


def print_board():
    # show board (dots are empty)
    print("\nCurrent matrix:")
    for r in range(dim):
        row = []
        for c in range(dim):
            if M[r, c] == -1:
                row.append(".")
            else:
                row.append(str(M[r, c]))
        print("  " + " ".join(row))
    print(f"{slots} moves remaining.\n")


def verify(value):
    # checking player gives an allowed value (row,col in range and empty cell)
    r, c = value
    if 0 <= r < dim and 0 <= c < dim and M[r, c] == -1:
        return value
    else:
        value = input(f"Choose again. Enter row,col with 0..{dim-1}: ")
        try:
            r_str, c_str = value.split(",")
            value = (int(r_str), int(c_str))
        except:
            value = (-1, -1)
        return verify(value)
        
def intelligent(slots):
    # "intelligent" strategy for bot (kept similar; bot just picks a random empty cell)
    empties = np.argwhere(M == -1)
    idx = np.random.randint(0, len(empties))
    r, c = empties[idx]
    return int(r), int(c)
    
def intelligent_0(slots, player_1_move):
    if player_1_move:
        r, c = player_1_move
        print(f"Player 1 (BOT1) played at ({r},{c}). BOT0 will base its move on this.")
        # If the column is 1 or 3, BOT0 goes to the right
        if c % 2 == 0:  # columns 1 and 3 (0-indexed)
            # Check if the right column is available
            if c + 1 < dim and M[r, c + 1] == -1:
                return r, c + 1
        # If the column is 2 or 4, BOT0 goes to the left
        elif c % 2 == 1:  # columns 2 and 4 (0-indexed)
            # Check if the left column is available
            if c - 1 >= 0 and M[r, c - 1] == -1:
                return r, c - 1

        # If the selected adjacent column is taken, just pick a random move
        return intelligent(slots)
    else:
        # If player 1 hasn't played yet, do a random move
        empties = np.argwhere(M == -1)
        idx = np.random.randint(0, len(empties))
        r, c = empties[idx]
        return int(r), int(c)


def winner():
    det_val = int(round(np.linalg.det(M)))
    print("\nFinal matrix:")
    print(M)
    print(f"det(M) = {det_val}")

    if det_val == 0:
        print("Determinant is 0 -> 0-player wins.")
    else:
        print("Determinant is nonzero -> 1-player wins.")


def game(player):
    global slots, player_1_move

    print_board()

    if slots == 0:
        winner()
        return

    if player == BOT0:
        take = intelligent_0(slots, player_1_move)
        r, c = take

        print(f"Bot filled ({r},{c}) with 0.")
        M[r, c] = 0
        slots = slots - 1

        if slots == 0:
            winner()
            return

        game(BOT1)

    if player == BOT1:
        take = intelligent(slots)
        r, c = take

        print(f"Bot filled ({r},{c}) with 1.")
        M[r, c] = 1
        player_1_move = r, c
        slots = slots - 1

        if slots == 0:
            winner()
            return

        game(BOT0)


game(1)
