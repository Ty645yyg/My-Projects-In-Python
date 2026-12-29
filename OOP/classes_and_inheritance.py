"""A small introduction to classes, methods, and inheritance."""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        """Return a generic sound."""
        return "Some sound"


class Dog(Animal):
    def speak(self):
        """Override the parent class method."""
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


if __name__ == "__main__":
    pets = [Dog("Rex"), Cat("Murka")]
    for pet in pets:
        print(f"{pet.name}: {pet.speak()}")
