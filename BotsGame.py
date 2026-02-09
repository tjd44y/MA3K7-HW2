import numpy as np

dim = 5
slots = dim * dim  

num_trials = 10000

BOT0 = 0
BOT1 = 1

M = -1 * np.ones((dim, dim), dtype=int)

player_1_move = None

bot0_wins = 0
bot1_wins = 0


def intelligent(slots):
    empties = np.argwhere(M == -1)

    def is_orthogonally_adjacent_to_zero(r, c):
        neighbors = [(r-1,c),(r+1,c),(r, c-1), (r, c+1)]
        for nr, nc in neighbors:
            if 0 <= nr < dim and 0 <= nc < dim:
                if M[nr, nc] == 0:
                    return True
        return False

    valid_moves = [move for move in empties if not is_orthogonally_adjacent_to_zero(move[0], move[1])]

    if valid_moves:
        idx = np.random.randint(0, len(valid_moves))
        r, c = valid_moves[idx]
    else:
        idx = np.random.randint(0, len(empties))
        r, c = empties[idx]

    return int(r), int(c)
    

def intelligent_0(slots, player_1_move):
    if player_1_move is None:
        empties = np.argwhere(M == -1)
        r, c = empties[np.random.randint(len(empties))]
        return int(r), int(c)

    r, c = player_1_move

    if dim % 2 == 1 and c == dim - 1:
        if M[r, c] == -1:
            return r, c
        else:
            for rr in range(dim):
                if M[rr, c] == -1:
                    return rr, c

    if c % 2 == 0 and c + 1 < dim:
        if M[r, c + 1] == -1:
            return r, c + 1

    if c % 2 == 1:
        if M[r, c - 1] == -1:
            return r, c - 1

    empties = np.argwhere(M == -1)
    r, c = empties[np.random.randint(len(empties))]
    return int(r), int(c)


def winner():
    global bot0_wins, bot1_wins
    det_val = int(round(np.linalg.det(M)))

    if det_val == 0:
        bot0_wins += 1
    else:
        bot1_wins += 1 


def game(player):
    global slots, player_1_move

    if slots == 0:
        winner()
        return

    if player == BOT0:
        take = intelligent_0(slots, player_1_move)
        r, c = take

        M[r, c] = 0
        slots = slots - 1

        if slots == 0:
            winner()
            return

        game(BOT1)

    if player == BOT1:
        take = intelligent(slots)
        r, c = take

        M[r, c] = 1
        player_1_move = r, c
        slots = slots - 1

        if slots == 0:
            winner()
            return

        game(BOT0)


for _ in range(num_trials):
    M = -1 * np.ones((dim, dim), dtype=int)
    slots = dim * dim
    player_1_move = None
    game(BOT1)

print(f"BOT0 (0) wins: {bot0_wins}")
print(f"BOT1 (1) wins: {bot1_wins}")
