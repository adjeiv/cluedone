from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

scarlett = Player(name="Scarlett", num_cards=3, idx=4)
peacock = Player(name="Peacock", num_cards=3, idx=5)
meadow = Player(name="Meadow-Brook", num_cards=3, idx=0)
mustard = Player(name="Mustard", num_cards=3, idx=1)
green = Player(name="Green", num_cards=3, idx=2)
plum = ObservedPlayer(name="Plum", num_cards=3, idx=3, hand=["dagger", "hall", "lounge"])

players = [
    scarlett, peacock, meadow, mustard, green, plum
]

moves = [
    Move("mrs peacock, lead pipe, kitchen", maker=meadow, answerer=mustard),
    Move("billiard room, reverend green, candlestick", maker=mustard, answerer=green),
    Move("ballroom, mrs peacock, candlestick", maker=green, answerer=None),
    Move("ballroom, candlestick, mrs peacock", maker=plum, answerer=green, card_shown="candlestick"),
    Move("ballroom, mrs peacock, wrench", maker=scarlett, answerer=None),
    Move("ballroom, rope, mrs peacock", maker=peacock, answerer=None)
]

run_game(players, moves)