class TrafficLight:
    """A class representing a traffic light."""

    permissible_values = ['green', 'yellow', 'red', 'yellow']

    def __init__(self):
        """Initialize the traffic light with a green signal."""
        self._index = 0
        self.current_signal = self.permissible_values[self._index]

    def next_signal(self):
        """Switch to the next traffic light signal."""
        self._index = (self._index + 1) % len(self.permissible_values)
        self.current_signal = self.permissible_values[self._index]


if __name__ == "__main__":
    tl = TrafficLight()
    for _ in range(6):
        print(tl.current_signal)
        tl.next_signal()
