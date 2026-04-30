class Game:
    """A class representing a basketball game"""

    def __init__(self, teams):
        """Initialize the game with team names and zero scores"""
        self.command1 = teams.get('command1')
        self.command2 = teams.get('command2')
        self.score1 = 0
        self.score2 = 0

    def ball_thrown(self, command, points):
        """Add points to the specified team"""
        if command == 1:
            self.score1 += points
        elif command == 2:
            self.score2 += points

    def get_score(self):
        """Return the current score as a tuple"""
        return self.score1, self.score2

    def get_winner(self):
        """Return the name of the winning team or 'Ничья'"""
        if self.score1 > self.score2:
            return self.command1
        elif self.score2 > self.score1:
            return self.command2
        return 'Ничья'
