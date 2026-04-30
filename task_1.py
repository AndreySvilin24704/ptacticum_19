class Dog:
    """A simple class representing a dog"""

    def __init__(self, name):
        self.name = name

    def say(self):
        print("Гав!")

    def __str__(self):
        return self.name


if __name__ == "__main__":
    small_dog = Dog('Снупи')
    print(small_dog)
    small_dog.say()
    print('Кличка собаки', small_dog.name)
