from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

blair = Player("Blair", num_cards=20, idx=0) # hand=["lounge", "conservatory", "ballroom", "lead pipe", "professor plum"])
adam = ObservedPlayer("Adam", num_cards=20, idx=1, hand=["reverend green", "mrs peacock", "mrs meadow-brook", "dagger", "hall"])
luke = Player("Luke", num_cards=20, idx=2)
walrus = Player("Walrus", num_cards=20, idx=3) # , hand=["study", "library", "candlestick", "colonel mustard"]),

players = [blair, adam, luke, walrus]
# TODO:
# add mrs meadow-brook

moves = [
    Move(request="miss scarlett, dagger, conservatory", maker=blair, answerer=adam, card_shown="dagger"),
    Move(request="lounge, miss scarlett, dagger", maker=adam, answerer=blair, card_shown="lounge"),
    Move(request="ballroom, reverend green, revolver", maker=blair, answerer=adam, card_shown="reverend green"),
    Move(request="hall, miss scarlett, dagger", maker=adam, answerer=None),
    Move(request="kitchen, candlestick, mrs meadow-brook", maker=luke, answerer=walrus, card_shown="candlestick"),
    Move(request="mrs peacock, dagger, dining room", maker=walrus, answerer=adam, card_shown="dagger"),
    Move(request="billiard room, colonel mustard, revolver", maker=blair, answerer=luke, card_shown="revolver"),
    Move(request="study, mrs peacock, lead pipe", maker=adam, answerer=walrus, card_shown="study"),
    Move(request="mrs peacock, study, lead pipe", maker=luke, answerer=walrus, card_shown="study"),
    Move(request="conservatory, miss scarlett, revolver", maker=walrus, answerer=blair, card_shown="conservatory"),
    Move(request="miss scarlett, library, candlestick", maker=blair, answerer=walrus, card_shown="library"),
    Move(request="mrs peacock, lead pipe, library", maker=adam, answerer=walrus, card_shown="library"),
    Move(request="hall, reverend green, wrench", maker=luke, answerer=adam, card_shown="reverend green"),
    Move(request="ballroom, miss scarlett, rope", maker=walrus, answerer=blair, card_shown="ballroom"),
    Move(request="hall, miss scarlett, candlestick", maker=blair, answerer=adam, card_shown="hall"),
    Move(request="mrs peacock, lead pipe, hall", maker=adam, answerer=blair, card_shown="lead pipe"),
    Move(request="lounge, rope, professor plum", maker=luke, answerer=blair, card_shown="lounge"),
    Move(request="kitchen, rope, colonel mustard", maker=walrus, answerer=luke, card_shown="kitchen"),
    Move(request="dining room, rope, mrs peacock", maker=adam, answerer=None),
]

run_game(players, moves)