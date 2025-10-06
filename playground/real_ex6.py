from move import Move
from cluedone.player import Player, ObservedPlayer
from run import run_game

kristen = ObservedPlayer(name="Kristen", num_cards=3, idx=5, hand=["mrs meadow-brook", "lead pipe", "ballroom"])
meadow = Player(name="Meadow-Brook", num_cards=3, idx=0)
peacock = Player(name="Peacock", num_cards=3, idx=1)
plum = Player(name="Plum", num_cards=3, idx=2)
scarlett = Player(name="Scarlett", num_cards=3, idx=3)
green = Player(name="Green", num_cards=3, idx=4)

players = [kristen, meadow, peacock, plum, scarlett, green]

moves = [
    Move(request="library, reverend green, candlestick", maker=kristen, answerer=meadow, card_shown="candlestick"),
    Move(request="dining room, reverend green, lead pipe", maker=meadow, answerer=peacock),
    Move(request="dining room, mrs peacock, wrench", maker=peacock, answerer=plum),
    Move(request="ballroom, colonel mustard, candlestick", maker=plum, answerer=green),
    Move(request="ballroom, professor plum, candlestick", maker=scarlett, answerer=kristen, card_shown="ballroom"),
    Move(request="lounge, rope, professor plum", maker=green, answerer=peacock),
    Move(request="kitchen, mrs peacock, dagger", maker=kristen, answerer=plum, card_shown="mrs peacock"),
    Move(request="lounge, professor plum, lead pipe", maker=meadow, answerer=peacock),
    Move(request="study, professor plum, dagger", maker=peacock, answerer=plum),
    Move(request="kitchen, professor plum, lead pipe", maker=plum, answerer=kristen, card_shown="lead pipe"),
    Move(request="kitchen, professor plum, wrench", maker=scarlett, answerer=meadow),
    Move(request="conservatory, reverend green, lead pipe", maker=green, answerer=kristen, card_shown="lead pipe"),
    Move(request="kitchen, professor plum, dagger", maker=kristen, answerer=peacock, card_shown="professor plum"),
    Move(request="hall, reverend green, dagger", maker=meadow, answerer=peacock),
    Move(request="library, miss scarlett, lead pipe", maker=peacock, answerer=plum),
    Move(request="ballroom, professor plum, rope", maker=plum, answerer=kristen, card_shown="ballroom"),
    Move(request="kitchen, colonel mustard, rope", maker=kristen, answerer=peacock, card_shown="rope"),
    Move(request="library, colonel mustard, wrench", maker=peacock, answerer=plum),
    Move(request="conservatory, mrs meadow-brook, dagger", maker=plum, answerer=scarlett),
    Move(request="hall, colonel mustard, candlestick", maker=scarlett, answerer=green),
    Move(request="hall, mrs meadow-brook, wrench", maker=green, answerer=kristen, card_shown="mrs meadow-brook"),
    Move(request="hall, colonel mustard, dagger", maker=kristen, answerer=scarlett, card_shown="dagger"),
]

run_game(players, moves)