from items import all_items
from game import Game
from player import Player

def process_players(players: str) -> list[str]:
    players = [x.strip().upper() for x in players.split(",")]
    if len(players) < 2 or len(players) > 6:
        raise ValueError("Must have between 2 and 6 players for Cluedo.")

    return players

def process_player(player: str, players: list[str]) -> list[Player]:
    processed_player = player.strip().upper()
    
    if processed_player not in players:
        raise ValueError("You must be in the given list of players.")
    
    return processed_player

def collect_players(our_player: str, players: list[str]):
    # TODO: fix this.
    result = []

    for idx, player in enumerate(players):
        ours = (player == our_player)
        result.append(Player(name=player, num_cards=10, idx=idx, ours=ours))

    return result

def process_items(items: str) -> list[str]:
    items = [x.strip() for x in items.split(",")]

    if remaining := set(items) - set(all_items):
        raise ValueError(f"You must enter valid items. The following are invalid: {remaining}")
    
    return items

# We will first start in player mode ONLY.

if __name__ == "__main__":
    players = input("Enter the players for today's game in the order they are sitting.")
    players = process_players(players)

    player = input("Who are you today?")
    player = process_player(player, players)

    players = collect_players(player, players)

    game = Game(players)

    items = input("Which items do you have in your hand?")
    items = process_items(items)

    our_player = game.get_player(player)

    for item in items:
        game.process_has(our_player, item)
    
    starter = input("Who will start the game?")
    player_idx = game.get_player(starter).idx

    while True:
        current_player = game.players[player_idx]

        request = input(f"Enter the combination requested by {current_player.name if current_player != our_player else 'you'}")
        answerer = input("Enter the player to respond, or 'me' if it was you.")

        if answerer.strip().upper() == "ME":
            # we already have this information
            answerer = our_player
        elif answerer.strip().upper() == "NA":
            answerer = None
        else:
            answerer = game.get_player(answerer.strip().upper())
        
        game.process_move(request, current_player, answerer)

        if current_player == our_player and answerer:
            card_shown = input("Enter the card that was shown to you.")
            game.process_has(answerer, card_shown.strip().lower())

        # we do this instead of modulo in case things get weird with players exiting the game
        player_idx += 1
        if player_idx == len(players):
            player_idx = 0