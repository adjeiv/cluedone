from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

white = Player(name="White", num_cards=20, idx=0)
canary = ObservedPlayer(name="Canary", num_cards=20, idx=1, hand=["professor plum", "mrs meadow-brook", "miss scarlett", "reverend green", "ballroom", "conservatory"])
plum = Player(name="Plum", num_cards=20, idx=2)

players = [
    white, canary, plum
]

moves = [
    Move(request="ballroom, revolver, ballroom", maker=white, answerer=canary, card_shown="ballroom"),
    Move(request="ballroom, professor plum, candlestick", maker=canary, answerer=white, card_shown="candlestick"),
    Move(request="conservatory, revolver, reverend green", maker=plum, answerer=canary, card_shown="reverend green"),
    Move(request="conservatory, dagger, professor plum", maker=white, answerer=canary, card_shown="professor plum"),
    Move(request="conservatory, mrs meadow-brook, revolver", maker=canary, answerer=None),
    Move(request="lounge, lead pipe, professor plum", maker=plum, answerer=white),
    Move(request="lounge, reverend green, lead pipe", maker=white, answerer=canary, card_shown="reverend green"),
    Move(request="conservatory, mrs peacock, revolver", maker=canary, answerer=white, card_shown="mrs peacock"),
    Move(request="dining room, mrs meadow-brook, revolver", maker=plum, answerer=white),
    Move(request="dining room, mrs meadow-brook, lead pipe", maker=white, answerer=canary, card_shown="mrs meadow-brook"),
    Move(request="lounge, miss scarlett, revolver", maker=canary, answerer=plum, card_shown="lounge"),
    Move(request="ballroom, revolver, mrs peacock", maker=plum, answerer=white),
    Move(request="lounge, colonel mustard, rope", maker=white, answerer=plum),
    Move(request="billiard room, miss scarlett, revolver", maker=canary, answerer=plum, card_shown="billiard room"),
    Move(request="conservatory, mrs meadow-brook, revolver", maker=plum, answerer=canary, card_shown="conservatory"),
    Move(request="ballroom, dagger, colonel mustard", maker=white, answerer=canary, card_shown="ballroom"),
    Move(request="lounge, miss scarlett, dagger", maker=plum, answerer=canary, card_shown="miss scarlett"),
    Move(request="kitchen, dagger, mrs meadow-brook", maker=white, answerer=canary, card_shown="mrs meadow-brook"),
    Move(request="library, miss scarlett, revolver", maker=canary, answerer=white, card_shown="library"),
    Move(request="hall, colonel mustard, revolver", maker=plum, answerer=None),
    Move(request="study, rope, mrs meadow-brook", maker=white, answerer=canary, card_shown="mrs meadow-brook"),
    Move(request="hall, miss scarlett, revolver", maker=canary, answerer=plum, card_shown="hall"),
    Move(request="library, wrench, reverend green", maker=plum, answerer=white),
    Move(request="library, candlestick, miss scarlett", maker=white, answerer=canary, card_shown="miss scarlett"),
]

# can get rid of dining room. do we know that white has dining room?
# when we mark revolver, we should also strip from constraints.

# how to figure out kitchen vs study?
# okay, white asks lounge/colonel mustard/rope.
# we know that we have eliminated colonel mustard, so just lounge / rope.
#
venues = ["kitchen", "study"]


run_game(players, moves)