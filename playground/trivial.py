# Runs a trivial game.
# Somehow, nobody has the very first combination requested so it must be that one.
from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

players = [
    ObservedPlayer(name="VICTORIA", num_cards=2, idx=0, hand=["dagger", "conservatory", "professor plum"]),
    Player(name="DAVID", num_cards=2, idx=1),
    Player(name="MIKE", num_cards=2, idx=2),
    Player(name="JIM", num_cards=2, idx=3),
    Player(name="PETER", num_cards=2, idx=4),
]

moves = [
    Move(request="candlestick, colonel mustard, ballroom", maker=players[0], answerer=None, card_shown=None),
]

hand = ["dagger", "conservatory", "professor plum"]

run_game(players, hand, moves)