import random

def __print_turn(card, bingo_turn, super_bingo_turn):
    print("  Bingo @{0} , Super Bingo @{1}".format(bingo_turn+1, super_bingo_turn+1))

def __gen_card(history, yrotsih, rows, cols, min_turns = None, max_turns = None):
    '''
    Generate a card of size `rows*cols` with entries from `history` together
    with at what time rows are going to be filled.
    '''
    if min_turns is None:
        min_turns = 0
    if max_turns is None:
        max_turns = len(history)

    while True:
        entries = [x for x in history[0:max_turns+1]]
        random.shuffle(entries)
        card = [entries[r*cols:r*cols+cols] for r in range(rows)]

        rows_timings = [max([yrotsih[x] for x in xs]) for xs in card]
        cols_timings = [max([yrotsih[x] for x in [card[j][i] for j in range(rows)]]) for i in range(cols)]

        bingo_rows = min(rows_timings)
        bingo_cols = min(cols_timings)
        bingo_diag = len(history)
        if rows == cols:
            bingo_diag = min(max([yrotsih[x] for x in [card[i][i] for i in range(cols)]]),
                             max([yrotsih[x] for x in [card[i][cols-i-1] for i in range(cols)]]))

        bingo = min(bingo_rows, bingo_cols, bingo_diag)
        super_bingo = max(rows_timings)

        if (bingo < min_turns):
            continue
        if (max_turns < super_bingo):
            continue

        return (card, bingo, super_bingo)

def gen_cards(history, n, rows, cols, winner_turns = [], verbose = True):
    '''
    Generate `n` cards such that only one player wins each individual number of
    rows and never the same player wins twice; no card wins any rows prior to
    `min_turns` and all rows must be won prior to `max_turns`.
    '''
    yrotsih = {}
    for i in range(len(history)):
        yrotsih[history[i]] = i

    if len(winner_turns) == 0:
        winner_turns.append(len(history)-1)

    cards = []

    winner_turns.sort()
    min_turns = 0 if len(winner_turns) == 1 else winner_turns[-2]
    max_turns = winner_turns[-1]

    if verbose:
        print("Generating Cards")

    for i in range(len(winner_turns)-1):
        while True:
            card, bingo_turn, super_bingo_turn = __gen_card(history, yrotsih, rows, cols, winner_turns[i])

            if super_bingo_turn < max_turns:
                continue
            if bingo_turn != winner_turns[i]:
                continue

            if verbose:
                __print_turn(card, bingo_turn, super_bingo_turn)
            cards.append(card)
            break

    while True:
        card, bingo_turn, super_bingo_turn = __gen_card(history, yrotsih, rows, cols, min_turns+1, max_turns)
        if super_bingo_turn != winner_turns[-1]:
            continue

        if verbose:
            __print_turn(card, bingo_turn, super_bingo_turn)
        cards.append(card)
        break

    while len(cards) < n:
        card, bingo_turn, super_bingo_turn = __gen_card(history, yrotsih, rows, cols, min_turns+1)

        if super_bingo_turn <= max_turns:
            continue

        if verbose:
            __print_turn(card, bingo_turn, super_bingo_turn)
        cards.append(card)

    if verbose:
        print("")
    return cards
