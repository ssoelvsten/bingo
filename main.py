import argparse
import random
from pathlib import Path
import sys

from gen import gen_cards
from html import card_to_html, cards_to_html

################################################################################
# Argument Parsing
################################################################################

parser = argparse.ArgumentParser(
    prog="gen",
    description='Generate (Un)fair Bingo Cards.',
)
parser.add_argument('history', metavar='path', type=str,
                    help='file name to use as the draw history')
parser.add_argument('count', metavar='n', type=int,
                    help='number of cards to generate')
parser.add_argument('--rows', metavar='n', type=int, default=None,
                    help='number of rows')
parser.add_argument('--cols', metavar='n', type=int, default=None,
                    help='number of columns')
parser.add_argument('--theme', type=str, default=None,
                    help='theme [XMas] to apply to visual outputs')
parser.add_argument('--winnerturns', metavar='t', type=str, default="",
                    help='space separated list of turns for the winners; the last is the super bingo')
parser.add_argument('--verbose', action="store_true",
                    help='verbose output of each cards bingo and super bingo')

args = parser.parse_args()

with open(args.history, 'r') as file:
    history = [x for x in file.read().split('\n') if len(x) > 0]

winner_turns = [int(x)-1 for x in args.winnerturns.split(' ')]
if len(winner_turns) == 0:
    winner_turns = [len(history)-1]

rows = args.rows
cols = args.cols
if rows is None:
    rows = cols
if cols is None:
    cols = rows

if rows is None:
    rows = 4
    cols = 4

################################################################################
# Generate bingo cards
################################################################################
cards = gen_cards(history, args.count, rows, cols, winner_turns, args.verbose)

if args.verbose:
    print("Generated {0} cards".format(len(cards)))

################################################################################
# Write cards to file(s)
################################################################################
mangled_indices = [i+1 for i in range(args.count)]
random.shuffle(mangled_indices)

Path("./out").mkdir(parents=True, exist_ok=True)

for i in range(len(cards)):
    card = cards[i]
    i_mangle = mangled_indices[i]

    with open('./out/{0}.txt'.format(i_mangle), 'w') as file:
        for xs in card:
            file.writelines("\n".join(xs))
            file.write("\n")

    with open('./out/{0}.html'.format(i_mangle), 'w') as file:
        file.write(card_to_html(card))

with open('./out.html', 'w') as file:
    file.write(cards_to_html(cards, args.theme, mangled_indices))
