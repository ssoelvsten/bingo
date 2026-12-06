import random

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

        timings = [max([yrotsih[x] for x in xs]) for xs in card]
        timings.sort()

        if (timings[0] < min_turns):
            continue
        if (max_turns < timings[-1]):
            continue

        return (card, timings)

def __print_card(i, card, timings):
    print("  Card {0}: bingo @{1} & super bingo @{2}".format(i+1, timings[0]+1, timings[-1]+1))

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
            card, timings = __gen_card(history, yrotsih, rows, cols, winner_turns[i])

            if timings[-1] < max_turns:
                continue
            if timings[0] != winner_turns[i]:
                continue

            if verbose:
                __print_card(i, card, timings)
            cards.append(card)
            break

    while True:
        card, timings = __gen_card(history, yrotsih, rows, cols, min_turns+1, max_turns)
        if verbose:
            __print_card(len(winner_turns)-1, card, timings)
        cards.append(card)
        break

    while len(cards) < n:
        card, timings = __gen_card(history, yrotsih, rows, cols, min_turns+1)

        if timings[-1] <= max_turns:
            continue

        if verbose:
            __print_card(len(cards), card, timings)
        cards.append(card)

    if verbose:
        print("")
    return cards
