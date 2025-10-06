from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

deli = Player(name="Deli", num_cards=6, idx=0)
james = ObservedPlayer(name="James", num_cards=6, idx=1, hand=["candlestick", "lead pipe", "lounge", "conservatory", "billiard room", "library"])
zeuz = Player(name="Zeuz", num_cards=6, idx=2)

players = [deli, james, zeuz]

# unfortunate because they did not show us the cards.

moves = [
    Move(request="lounge, mrs meadow-brook, candlestick", maker=deli, answerer=james, card_shown="candlestick"),
    Move(request="dining room, professor plum, dagger", maker=james, answerer=deli),
    Move(request="conservatory, colonel mustard, lead pipe", maker=deli, answerer=james, card_shown="lead pipe"),
    Move(request="lounge, professor plum, rope", maker=james, answerer=deli),
    Move(request="conservatory, miss scarlett, dagger", maker=zeuz, answerer=james), # this ruins it because we don't know who answered... it will either be James or Deli, not None
    Move(request="ballroom, mrs meadow-brook, candlestick", maker=deli, answerer=james),
    Move(request="hall, mrs meadow-brook, revolver", maker=james, answerer=zeuz),
    Move(request="kitchen, mrs meadow-brook, rope", maker=deli, answerer=zeuz),
    Move(request="study, miss scarlett, wrench", maker=james, answerer=zeuz),
    Move(request="billiard room, professor plum, wrench", maker=zeuz, answerer=james),
    Move(request="professor plum, kitchen, wrench", maker=deli, answerer=zeuz),
    Move(request="professor plum, kitchen, wrench", maker=james, answerer=zeuz),
    Move(request="study, professor plum, wrench", maker=zeuz, answerer=None),
    Move(request="hall, professor plum, wrench", maker=zeuz, answerer=None),
    Move(request="ballroom, professor plum, wrench", maker=deli, answerer=zeuz),
]

run_game(players, moves)