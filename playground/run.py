from cluedone.player import Player, ObservedPlayer
from cluedone.game import Game
from move import Move


def run_game(players: list[Player], moves: list[Move]):
    game = Game(players)

    for player in players:
        if isinstance(player, ObservedPlayer):
            for item in player.hand:
                game.process_has(player, item)

    for idx, move in enumerate(moves):
        print(f"Processing move: {move.request}")
        if game.process_move(move.request, move.maker, move.answerer):
            print(game.solution)
            break

        if move.answerer and move.card_shown:
            if game.process_has(move.answerer, move.card_shown):
                print(game.solution)
                break

    print(f"Solved at move {idx + 1} with current solution: {game.solution}")