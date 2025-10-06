from cluedone.disjunct import Disjunct, DisjunctItem
from cluedone.player import Player, ObservedPlayer
from cluedone.items import all_items
import itertools

class Game:
    def __init__(self, players: list[Player]):
        # TODO: why not support more than 1?.
        if sum(isinstance(player, ObservedPlayer) for player in players) > 1:
            raise ValueError("The number of 'our' players must be either 0 (observation mode) or 1 (player mode).")

        self.players = sorted(players, key=lambda x : x.idx)
        self.solution = set()
        self.accounted = set()

        for player in players:
            if isinstance(player, ObservedPlayer):
                for item in player.hand:
                    self.process_has(player, item)
                for item in (item for item in all_items if item not in player.hand):
                    self.process_not_has(player, item)


    def get_player(self, name: str) -> Player:
        for player in self.players:
            if player.name == name:
                return player
        raise ValueError(f"Player {name} not found.")
    
    def get_item(self, player: Player, item: str):
        info_class = player.get_info_class(item)
        return info_class.get_item(item)
    
    def strip_from_constraints(self, player: Player, item: str):
        # Strip the item from constraints
        for disjunct in player.disjuncts:
            disjunct.strip(DisjunctItem(item, holds=False))
            if card := disjunct.truth_value:
                self.set_item(player, card.item, val=card.holds)
        
    def add_disjunct(self, player: Player, disjunct: set[str]):
        pruned_disjunct = []
        for element in disjunct:
            info_class = player.get_info_class(element)
            # if we definitely know we do not have the element, don't bother adding it
            if element in info_class.definites(has=False):
                continue

            if not any(other_player.get_item(element) is True for other_player in (x for x in self.players if x.name != player.name)):
                pruned_disjunct.append(DisjunctItem(element))

        # if len(pruned_disjunct) == 0:
        #     raise ValueError(f"Something went wrong, we entirely pruned disjunct {disjunct}")
        disjunct_ = Disjunct(items=pruned_disjunct)

        if card := disjunct_.truth_value:
            self.set_item(player, card.item, val=card.holds)
        else:
            player.disjuncts.append(disjunct_)
    
    def set_item(self, player: Player, item: str, val: bool):
        info_class = player.get_info_class(item)

        if info_class.get_item(item) == val:
            return
        info_class.set_item(item, val=val)

        if val is False:
            # if someone doesn't have something, prune constraints accordingly
            self.strip_from_constraints(player, item)
        else:
            print(f"Setting {item} on {player.name} to true")
            # if someone does have something, set that for every other player to false
            for other_player in [other_player for other_player in self.players if player.name != other_player.name]:
                self.set_item(other_player, item, val=False)
            
            if len(player.definites) == player.num_cards:
                print(f"Reached capacity for {player.name} with {player.definites}")
                # if person has reached max number of cards, set every other item to false
                # player.disjuncts = []
                for remnant in (set(all_items) - set(player.definites)):
                    self.set_item(player, remnant, val=False)

    def parse_request(self, request: str) -> list[str]:
        return [x.strip().lower() for x in request.split(',')]

    def process_move(self, request: str, maker: Player, answerer: Player | None):
        request = self.parse_request(request)

        # need to handle appropriately that everyone said NO up until the answerer.
        final_idx = answerer.idx if answerer else maker.idx
        start_idx = maker.idx + 1

        if final_idx < start_idx:
            final_idx += len(self.players)

        for idx in range(start_idx, final_idx):
            player = self.players[idx % len(self.players)]
            for item in request:
                self.process_not_has(player, item)

        if answerer:
            self.add_disjunct(answerer, request)
            self.prune_disjuncts(answerer)

            # we could also do things here on the "maker" for their extra disjunct.

        return self.check_solution()

    def process_has(self, player: Player, item: str):
        self.set_item(player, item, val=True)

        remaining_players = [other_player for other_player in self.players if player.name != other_player.name]
        for remaining_player in remaining_players:
            self.set_item(remaining_player, item, val=False)

        return self.check_solution()

    def process_not_has(self, player: Player, item: str):
        self.set_item(player, item, val=False)

    def process_incorrect_guess(self, guess: str, player: Player):
        # this means we have the disjunct not X or not Y or not Z
        # feels like a game-level thing. First we should see if we should prune it
        # if we know someone has X, then remove it.
        
        guess = self.parse_request(guess)
        pruned_disjunct = set()
        for item in guess:
            if item not in self.solution and not any(player.get_item(item) is True for player in self.players):
                pruned_disjunct.add(item)

        if len(pruned_disjunct) == 1:
            self.accounted.update(pruned_disjunct)
            # this means that SOMEONE has "kitchen", but we don't know who.
        else:
            pass

        self.check_solution()

    def prune_disjuncts(self, player: Player):
        if player.num_cards > 6 or len(player.definites) == player.num_cards:
            # Don't do anything, this is unrealistic.
            return
        
        cards_remaining = player.num_cards - len(player.definites)
        if len(player.disjuncts) < cards_remaining:
            return
        
        # now need to take n_disjuncts CHOOSE cards_remaining combinations

        # we need to make disjunct more of a first class citizen
        # so we can determine whether a disjunct is 'full' or not
        eligible_disjuncts = [disjunct for disjunct in player.disjuncts if disjunct.full and disjunct.all_holds]
        combinations = list(itertools.combinations(list(range(len(eligible_disjuncts))), cards_remaining))
        to_remove = set()
        for combination in combinations:
            sets = [set([item.item for item in eligible_disjuncts[combination_idx].items]) for combination_idx in combination]
            if not set.intersection(*sets):
                other_cards = set(all_items) - set.union(*sets, set(player.definites))
                for other_card in other_cards:
                    to_remove.add(other_card)
                # if there is no overlap, everything outside of these must be false
        
        for other_card in to_remove:
            self.set_item(player, other_card, val=False)

    def process_disjunct(self, player: Player, receiving_player: Player, disjunct: str):
        # this means giving_player gave receiving_player X or Y or Z.
        # does this affect receiving_player? It means that everyone (not X OR not Y OR not Z).
        # given X or Y or Z
        # prune disjunct based on existing information, then pass it to the player
        # I think we actually shouldn't need to do too much of pruning here.
        # If we already know that player player1 has Y, then when we give X or Y or Z to receiving player, it should automatically prune it.
        self.add_disjunct(player, set(x.strip().upper() for x in ",".split(disjunct)))

    def process_all(self):
        # When we process something, we need our global constraints too e.g. if everyone does NOT have something, then it is in the final solution.
        # Also, if the person reaches the max number of confirmed cards, we need to propagate that information as well.
        pass

    def add_to_solution(self, item: str):
        if item in self.solution:
            return
        
        print(f"Adding {item} to the solution.")
        self.solution.add(item)

        for player in self.players:
            self.process_not_has(player, item)

        self.check_solution()

    def check_solution(self) -> bool:
        # check whether there is one weapon/room/person that everyone definitely does not have.
        people = ["miss scarlett", "colonel mustard", "mrs peacock", "professor plum", "reverend green", "mrs meadow-brook"]
        venues = ["ballroom", "billiard room", "conservatory", "dining room", "hall", "kitchen", "library", "lounge", "study"]
        weapons = ["candlestick", "dagger", "lead pipe", "revolver", "rope", "wrench"]

        for ls in [people, venues, weapons]:
            if not any(item in self.solution for item in ls):
                for item in ls:
                    if all(player.get_item(item) is False for player in self.players):
                        self.add_to_solution(item)
                        break

            if not any(item in self.solution for item in ls):
                # check whether, for each item class, all players have accounted for (either has True or False set) all but ONE item
                # but you can only do this once for each list
                accounted_items = {item for item in ls if all(player.get_item(item) is not None for player in self.players)} # | self.accounted
                if (remnants := (set(ls) - accounted_items)) and len(remnants) == 1:
                    # Can't do this multiple times.

                    self.add_to_solution(list(remnants)[0])
            
        if len(self.solution) == 3:
            return True
        return False