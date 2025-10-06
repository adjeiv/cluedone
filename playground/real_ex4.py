from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

green = ObservedPlayer(name="Green", num_cards=6, idx=2, hand=["candlestick", "dagger", "lead pipe", "wrench", "billiard room", "colonel mustard"])
peacock = Player(name="Peacock", num_cards=6, idx=0)
scarlett = Player(name="Scarlett", num_cards=6, idx=1)

players = [
    green, peacock, scarlett
]

moves = [
    Move(request="miss scarlett, wrench, dining room", maker=peacock, answerer=scarlett),
    Move(request="dining room, dagger, professor plum", maker=scarlett, answerer=green, card_shown="dagger"),
    Move(request="lounge, candlestick, colonel mustard", maker=peacock, answerer=scarlett),
    Move(request="ballroom, reverend green, candlestick", maker=scarlett, answerer=green, card_shown="candlestick"),
    Move(request="billiard room, colonel mustard, revolver", maker=green, answerer=peacock, card_shown="revolver"),
    Move(request="conservatory, wrench, mrs meadow-brook", maker=peacock, answerer=scarlett),
    Move(request="conservatory, reverend green, wrench", maker=scarlett, answerer=green, card_shown="wrench"),
    Move(request="conservatory, colonel mustard, rope", maker=green, answerer=peacock, card_shown="conservatory"),
    Move(request="ballroom, miss scarlett, wrench", maker=peacock, answerer=scarlett),
    Move(request="billiard room, mrs meadow-brook, rope", maker=scarlett, answerer=green, card_shown="billiard room"),
    Move(request="ballroom, colonel mustard, rope", maker=green, answerer=None),
    Move(request="billiard room, colonel mustard, rope", maker=peacock, answerer=green, card_shown="billiard room"),
    Move(request="conservatory, mrs meadow-brook, rope", maker=scarlett, answerer=peacock),
    Move(request="billiard room, mrs meadow-brook, rope", maker=green, answerer=scarlett, card_shown="mrs meadow-brook"),
    Move(request="conservatory, dagger, mrs peacock", maker=peacock, answerer=green, card_shown="dagger"),
    Move(request="ballroom, lead pipe, mrs peacock", maker=scarlett, answerer=green, card_shown="lead pipe"),
    Move(request="ballroom, mrs peacock, rope", maker=green, answerer=None)
]

run_game(players, moves)