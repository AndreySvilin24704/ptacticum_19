import math


class Point:
    """A class representing a point on a plane."""

    def __init__(self, coords=(0, 0)):
        """Initialize a point with coordinates (x, y)."""
        self.x, self.y = coords

    def get_x(self):
        """Return the x coordinate."""
        return self.x

    def get_y(self):
        """Return the y coordinate."""
        return self.y

    def distance(self, other):
        """Return the distance to another point."""
        return math.hypot(self.x - other.x, self.y - other.y)

    def sum(self, other):
        """Return a new point as the sum of two points."""
        return Point((self.x + other.x, self.y + other.y))

    def __str__(self):
        """Return a string representation of the point."""
        return f"({self.x}, {self.y})"

    def __repr__(self):
        """Return an unambiguous string representation of the point."""
        return f"Point(({self.x}, {self.y}))"
