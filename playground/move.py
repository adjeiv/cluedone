from cluedone.player import Player

class Move:
    def __init__(self, request: str, maker: Player, answerer: Player | None = None, card_shown: str | None = None):
        self.request = request
        self.maker = maker
        self.answerer = answerer
        self.card_shown = card_shown
