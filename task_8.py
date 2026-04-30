class MorseMsg:
    """A class representing a Morse code message."""

    ENG = {
        '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
        '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
        '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
        '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
        '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
        '--..': 'Z'
    }

    RU = {
        '.-': 'А', '-...': 'Б', '.--': 'В', '--.': 'Г', '-..': 'Д',
        '.': 'Е', '...-': 'Ж', '--..': 'З', '..': 'И', '.---': 'Й',
        '-.-': 'К', '.-..': 'Л', '--': 'М', '-.': 'Н', '---': 'О',
        '.--.': 'П', '.-.': 'Р', '...': 'С', '-': 'Т', '..-': 'У',
        '..-.': 'Ф', '....': 'Х', '-.-.': 'Ц', '---.': 'Ч', '----': 'Ш',
        '--.-': 'Щ', '--.--': 'Ъ', '-.--': 'Ы', '-..-': 'Ь', '..-..': 'Э',
        '..--': 'Ю', '.-.-': 'Я'
    }

    VOWELS_ENG = set('AEIOUY')
    CONSONANTS_ENG = set('BCDFGHJKLMNPQRSTVWXZ')

    VOWELS_RU = set('АЕЁИОУЫЭЮЯ')
    CONSONANTS_RU = set('БВГДЖЗЙКЛМНПРСТФХЦЧШЩ')

    def __init__(self, code):
        """Initialize with Morse code string."""
        self.code = code.split()

    def eng_decode(self):
        """Decode to English."""
        return ''.join(self.ENG[c] for c in self.code)

    def ru_decode(self):
        """Decode to Russian."""
        return ''.join(self.RU[c] for c in self.code)

    def get_vowels(self, lang):
        """Return vowels in order."""
        if lang == 'eng':
            text = self.eng_decode()
            return [ch for ch in text if ch in self.VOWELS_ENG]
        if lang == 'ru':
            text = self.ru_decode()
            return [ch for ch in text if ch in self.VOWELS_RU]

    def get_consonants(self, lang):
        """Return consonants in order."""
        if lang == 'eng':
            text = self.eng_decode()
            return [ch for ch in text if ch in self.CONSONANTS_ENG]
        if lang == 'ru':
            text = self.ru_decode()
            return [ch for ch in text if ch in self.CONSONANTS_RU]
