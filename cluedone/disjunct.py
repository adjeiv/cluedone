class DisjunctItem:
    def __init__(self, item: str, holds: bool = True):
        self.item = item
        self.holds = holds

    def negate(self) -> "DisjunctItem":
        return DisjunctItem(item=self.item, holds=(not self.holds))
    
    def __eq__(self, other: "DisjunctItem"):
        if not isinstance(other, DisjunctItem):
            raise ValueError("Cannot compare.")
    
        return other.item == self.item and other.holds == self.holds

class Disjunct:
    def __init__(self, items: list[DisjunctItem]):
        self.items = items
        self._original_size = len(items)

    @property
    def full(self) -> bool:
        return len(self.items) == self._original_size

    def strip(self, item: DisjunctItem):
        # given that item holds, strip anywhere we see a contradiction
        negated_item = item.negate()
        self.items = [item for item in self.items if item != negated_item]

    @property
    def truth_value(self) -> DisjunctItem | None:
        if len(self.items) == 1:
            return self.items[0]
        return None
    
    @property
    def all_holds(self) -> bool:
        return all(item.holds for item in self.items)