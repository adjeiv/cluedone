from cluedone.disjunct import Disjunct


class Info:
    def __init__(self, cards: list[str]):
        self.cards = cards
        self.info = [None for _ in cards]

    def to_idx(self, item: str):
        idx = self.cards.index(item)
        if idx == -1:
            raise ValueError("Not found")
        return idx
    
    def set_item(self, item: str, val: bool):
        idx = self.to_idx(item)
        self.info[idx] = val

    def get_item(self, item: str):
        idx = self.to_idx(item)
        return self.info[idx]
    
    def definites(self, has: bool) -> list[str]:
        return [item for item, truth_val in zip(self.cards, self.info) if truth_val == has]
    
    @property
    def size(self) -> int:
        return len(self.cards)

class Player:
    def __init__(self, name: str, num_cards: int, idx: int):
        self.name = name
        self.num_cards = num_cards
        self.idx = idx
        self.weapons = Info(cards=["candlestick", "dagger", "lead pipe", "revolver", "rope", "wrench"])
        self.rooms = Info(cards=["ballroom", "billiard room", "conservatory", "dining room", "hall", "kitchen", "library", "lounge", "study"])
        self.people = Info(cards=["miss scarlett", "colonel mustard", "mrs peacock", "professor plum", "reverend green", "mrs meadow-brook"])
        self.disjuncts: list[Disjunct] = []
        self._cards = []

    @property
    def cards(self) -> list[str]:
        return self._cards
    
    def __repr__(self) -> str:
        return f"Player {self.name} at {self.idx}"
    
    def get_info_class(self, item: str) -> Info:
        potentials = [self.weapons, self.rooms, self.people]
        for cls in potentials:
            if item in cls.cards:
                return cls
            
        raise ValueError(f"Item {item} not found.")
    
    def get_item(self, item: str) -> bool | None:
        info_class = self.get_info_class(item)
        return info_class.get_item(item)
    
    @property
    def definites(self) -> list[str]:
        return [item for item in [*self.weapons.cards, *self.rooms.cards, *self.people.cards] if self.get_item(item) is True]

class ObservedPlayer(Player):
    def __init__(self, name: str, num_cards: int, idx: int, hand: list[str]):
        super().__init__(name, num_cards, idx)
        self.hand = hand