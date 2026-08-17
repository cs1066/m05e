### m05/kings-fixes.py

class Hand(object):
    '''Simple class that defines a player's hand'''

    # ...

    def __iadd__(self, other):
        self.hand += other
        return self
        # AI solution to the bug
        # if isinstance(other, str):
        #     self.hand.append(other)
        # else:
        #     self.hand.extend(other)
        # return self


def main():
    # ...

    # Deal cards to the two players
    for _ in range(5):
        # The bad lines
        # player1 += deck.pop(0)
        # player2 += deck.pop(0)
        # The corrected lines (or `player* += [deck.pop(0)]`)
        player1.append(deck.pop(0))
        player2.append(deck.pop(0))
