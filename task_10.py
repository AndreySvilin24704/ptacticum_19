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


class Segment:
    """
    A class representing a line segment defined by two points.

    Attributes:
        p1 (Point): First endpoint.
        p2 (Point): Second endpoint.
        one_intersection (bool): True if the segment intersects exactly one coordinate axis.
    """

    def __init__(self, p1, p2):
        """
        Initialize a segment with two points.

        Args:
            p1 (Point): First endpoint.
            p2 (Point): Second endpoint.
        """
        self.p1 = p1
        self.p2 = p2
        self.one_intersection = self._check_one_intersection()

    def _intersects_axis(self, x1, y1, x2, y2, axis):
        """Check intersection with x-axis or y-axis."""
        if axis == "x":
            return (y1 == 0 and y2 != 0) or (y2 == 0 and y1 != 0) or (y1 * y2 < 0)
        if axis == "y":
            return (x1 == 0 and x2 != 0) or (x2 == 0 and x1 != 0) or (x1 * x2 < 0)

    def _check_one_intersection(self):
        """Determine if the segment intersects exactly one axis."""
        x1, y1 = self.p1.x, self.p1.y
        x2, y2 = self.p2.x, self.p2.y

        x_axis = self._intersects_axis(x1, y1, x2, y2, "x")
        y_axis = self._intersects_axis(x1, y1, x2, y2, "y")

        return (x_axis + y_axis) == 1

    def __repr__(self):
        """Return string representation of the segment."""
        return f"Segment({self.p1}, {self.p2})"


class CoordinateSystem:
    """
    A class representing a coordinate system containing segments.
    """

    def __init__(self):
        """Initialize an empty list of segments."""
        self.segments = []

    def add_segment(self, segment):
        """
        Add a segment to the coordinate system.

        Args:
            segment (Segment): A segment to add.
        """
        self.segments.append(segment)

    def axis_intersection(self):
        """
        Count segments that intersect exactly one coordinate axis.

        Returns:
            int: Number of such segments.
        """
        return sum(1 for s in self.segments if s.one_intersection)
