from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

plum = ObservedPlayer(name="Plum", num_cards=3, idx=1, hand=["revolver", "billiard room", "conservatory"])
peacock = Player(name="Peacock", num_cards=3, idx=2)
scarlett = Player(name="Scarlett", num_cards=3, idx=3)
green = Player(name="Green", num_cards=3, idx=4)
meadow = Player(name="Meadow", num_cards=3, idx=5)
mustard = Player(name="Mustard", num_cards=3, idx=0)

players = [plum, peacock, scarlett, green, meadow, mustard]

moves = [
    Move(request="mrs meadow-brook, rope, ballroom", maker=mustard, answerer=scarlett),
    Move(request="lounge, professor plum, lead pipe", maker=plum, answerer=scarlett, card_shown="lounge"),
    Move(request="library, professor plum, lead pipe", maker=peacock, answerer=scarlett),
    Move(request="lounge, mrs meadow-brook, rope", maker=green, answerer=mustard),
    Move(request="dining room, reverend green, dagger", maker=meadow, answerer=mustard),
    Move(request="billiard room, miss scarlett, wrench", maker=mustard, answerer=plum, card_shown="billiard room"),
    Move(request="study, miss scarlett, wrench", maker=plum, answerer=peacock, card_shown="wrench"),
    Move(request="billiard room, mrs meadow-brook, revolver", maker=peacock, answerer=scarlett),
    Move(request="kitchen, miss scarlett, wrench", maker=scarlett, answerer=plum),
    Move(request="professor plum, wrench, lounge", maker=green, answerer=peacock),
    Move(request="library, professor plum, dagger", maker=meadow, answerer=mustard),
    Move(request="conservatory, mrs peacock, revolver", maker=mustard, answerer=plum, card_shown="conservatory"),
    Move(request="library, miss scarlett, lead pipe", maker=plum, answerer=peacock, card_shown="miss scarlett"),
    Move(request="miss scarlett, lounge, rope", maker=peacock, answerer=scarlett),
    Move(request="hall, colonel mustard, lead pipe", maker=scarlett, answerer=green),
    Move(request="conservatory, mrs peacock, candlestick", maker=green, answerer=meadow),
    Move(request="billiard room, professor plum, lead pipe", maker=meadow, answerer=plum, card_shown="billiard room"),
    Move(request="dining room, colonel mustard, candlestick", maker=mustard, answerer=green),
    Move(request="library, professor plum, dagger", maker=plum, answerer=scarlett, card_shown="professor plum"),
    Move(request="billiard room, mrs peacock, candlestick", maker=peacock, answerer=meadow),
    Move(request="billiard room, professor plum, revolver", maker=green, answerer=plum, card_shown="billiard room"),
    Move(request="kitchen, mrs meadow-brook, rope", maker=meadow, answerer=mustard),
    Move(request="hall, colonel mustard, candlestick", maker=mustard, answerer=green),
    Move(request="ballroom, reverend green, candlestick", maker=plum, answerer=meadow, card_shown="candlestick"),
    Move(request="ballroom, colonel mustard, revolver", maker=peacock, answerer=green),
    Move(request="hall, reverend green, revolver", maker=scarlett, answerer=meadow),
    Move(request="study, miss scarlett, dagger", maker=green, answerer=meadow),
    Move(request="study, mrs peacock, dagger", maker=meadow, answerer=None),
    Move(request="ballroom, mrs peacock, candlestick", maker=mustard, answerer=meadow),
    Move(request="conservatory, mrs peacock, dagger", maker=plum, answerer=None),
]

run_game(players, moves)