class NotSleeping:
    """A class representing a person who counts sheep."""

    def __init__(self, name, start_count=0):
        """Initialize the person with a name and an optional starting sheep count."""
        self.name = name
        self.count_sheeps = start_count

    def add_sheep(self):
        """Increment the number of counted sheep by one."""
        self.count_sheeps += 1


if __name__ == "__main__":
    human = NotSleeping('Мистер Смит')
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()
    human.add_sheep()

    mr_bean = NotSleeping('Мистер Бин', 9)
    mr_bean.add_sheep()
    mr_bean.add_sheep()
    mr_bean.add_sheep()

    print(human.name, 'насчитал', human.count_sheeps, 'овец')
    print(mr_bean.name, 'насчитал', mr_bean.count_sheeps, 'овец')
