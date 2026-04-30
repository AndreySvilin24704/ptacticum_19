class NotSleeping:
    """A class representing a person who counts sheep instead of sleeping."""

    def __init__(self, name, start_count=0):
        """Initialize the person with a name and an optional starting sheep count."""
        self.name = name
        self.count_sheeps = start_count

    def add_sheep(self):
        """Increment the number of counted sheep by one."""
        self.count_sheeps += 1

    def lost(self):
        """Reset the sheep count to zero."""
        self.count_sheeps = 0

    def get_count_sheeps(self):
        """Return the current number of counted sheep."""
        return self.count_sheeps


if __name__ == "__main__":
    human = NotSleeping('Мистер Смит')
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    print(human.name, 'насчитал', human.count_sheeps, 'овец')

    human.lost()
    print(human.name, 'насчитал', human.count_sheeps, 'овец')

    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    print(human.name, 'насчитал', human.get_count_sheeps(), 'овец')
