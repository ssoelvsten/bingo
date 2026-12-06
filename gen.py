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

def gen_cards(history, n, rows, cols, min_turns, max_turns):
    '''
    Generate `n` cards such that only one player wins each individual number of
    rows and never the same player wins twice; no card wins any rows prior to
    `min_turns` and all rows must be won prior to `max_turns`.
    '''
    yrotsih = {}
    for i in range(len(history)):
        yrotsih[history[i]] = i

    card, timings = __gen_card(history, yrotsih, rows, cols, min_turns, max_turns)
    cards = [card]
    winners = [(t, 0) for t in timings]

    while len(cards) < n:
        card, timings = __gen_card(history, yrotsih, rows, cols, min_turns)

        shadowings = sum([timings[i] < winners[i][0] for i in range(rows)])
        if shadowings > 1:
            continue

        new_winners = [(timings[i], len(cards)) if timings[i] < winners[i][0] else winners[i] for i in range(rows)]

        if shadowings == 0 and len(set([i for (_, i) in winners])) is not len(winners):
            continue

        winners = new_winners
        cards.append(card)

    return cards, winners
