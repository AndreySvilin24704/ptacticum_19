class User:
    """A class representing a website user."""

    def __init__(self, id, nick_name, first_name, last_name=None, middle_name=None, gender=None):
        """Initialize a user with required and optional attributes."""
        self.id = id
        self.nick_name = nick_name
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.gender = gender

    def update(self, **kwargs):
        """Update user attributes with provided keyword arguments."""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)

    def __str__(self):
        """Return a string representation of the user."""
        return f"{self.id} {self.nick_name} {self.first_name}"

    def __repr__(self):
        """Return an unambiguous string representation of the user."""
        return f"User(id={self.id}, nick_name='{self.nick_name}', first_name='{self.first_name}')"

