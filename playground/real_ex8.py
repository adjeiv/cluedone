from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

mustard = ObservedPlayer(name="Mustard", num_cards=3, idx=0, hand=["colonel mustard", "wrench", "lead pipe"])
plum = Player(name="Plum", num_cards=3, idx=1)
green = Player(name="Green", num_cards=3, idx=2)
meadow = Player(name="Meadow", num_cards=3, idx=3)
scarlett = Player(name="Scarlett", num_cards=3, idx=4)
peacock = Player(name="Peacock", num_cards=3, idx=5)

players = [
    mustard, plum, green, meadow, scarlett, peacock
]

moves = [
    Move(request="study, reverend green, wrench", maker=plum, answerer=peacock),
    Move(request="library, colonel mustard, dagger", maker=green, answerer=meadow),
    Move(request="hall, miss scarlett, wrench", maker=meadow, answerer=scarlett),
    Move(request="hall, reverend green, wrench", maker=scarlett, answerer=mustard, card_shown="wrench"),
    Move(request="study, reverend green, candlestick", maker=mustard, answerer=peacock, card_shown="study"),
    Move(request="miss scarlett, kitchen, candlestick", maker=plum, answerer=meadow),
    Move(request="kitchen, professor plum, wrench", maker=green, answerer=scarlett),
    Move(request="dining room, miss scarlett, wrench", maker=meadow, answerer=mustard, card_shown="wrench"),
    Move(request="lounge, reverend green, candlestick", maker=scarlett, answerer=peacock),
    Move(request="conservatory, colonel mustard, rope", maker=peacock, answerer=mustard, card_shown="colonel mustard"),
    Move(request="library, reverend green, candlestick", maker=mustard, answerer=plum, card_shown="library"),
    Move(request="dining room, candlestick, colonel mustard", maker=plum, answerer=mustard, card_shown="colonel mustard"),
    Move(request="library, mrs meadow-brook, revolver", maker=green, answerer=scarlett),
    Move(request="billiard room, miss scarlett, rope", maker=meadow, answerer=peacock),
    Move(request="conservatory, reverend green, candlestick", maker=scarlett, answerer=meadow),
    Move(request="ballroom, reverend green, candlestick", maker=peacock, answerer=green),
    Move(request="dining room, reverend green, candlestick", maker=mustard, answerer=None),
]

run_game(players, moves)