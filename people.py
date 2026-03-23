from abc import ABC


class Person(ABC):
    """Abstract class of a Person"""

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Name must be a string")

        self._name = value

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, new_age):
        if not isinstance(new_age, int):
            raise ValueError("Age must be an integer")

        self._age = new_age


class Customer(Person):
    """Class responsible for the client"""

    def __init__(self, name: str, age: int):
        super().__init__(name, age)
