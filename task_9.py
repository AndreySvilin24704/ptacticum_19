class StrandsDNA:
    """
    A class for storing DNA strands.

    Attributes:
        all_strands (list): A list containing all added DNA strands.
    """

    def __init__(self):
        """Initializes an empty list of DNA strands."""
        self.all_strands = []

    def add_strands(self, strands):
        """
        Adds DNA strands from a space-separated string.

        Args:
            strands (str): A string containing DNA strands separated by spaces.
        """
        self.all_strands.extend(strands.split())

    def get_max_strands(self):
        """
        Returns the longest DNA strands as a space-separated string.

        The result contains:
        - only strands with maximum length,
        - no duplicates,
        - strands sorted in lexicographical order.

        Returns:
            str: Space-separated string of unique longest strands,
                 or an empty string if no strands exist.
        """
        if not self.all_strands:
            return ""

        max_len = max(len(s) for s in self.all_strands)

        result = sorted({
            s for s in self.all_strands if len(s) == max_len
        })

        return " ".join(result)
