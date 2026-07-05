from abc import ABC, abstractmethod

# Abstract class
class Character(ABC):
    def __init__(self, name, health):
        self.name = name
        self.health = health

    @abstractmethod
    def attack(self):
        pass

    @abstractmethod
    def defend(self):
        pass


# Warrior subclass
class Warrior(Character):
    def __init__(self, name, health, weapon):
        super().__init__(name, health)
        self.weapon = weapon

    def attack(self):
        print(f"Warrior {self.name} {self.weapon} bilan hujum qildi")

    def defend(self):
        print(f"Warrior {self.name} himoyalanmoqda")


# Mage subclass
class Mage(Character):
    def __init__(self, name, health, magic):
        super().__init__(name, health)
        self.magic = magic

    def attack(self):
        print(f"Mage {self.name} {self.magic} sehr ishlatdi")

    def defend(self):
        print(f"Mage {self.name} sehr bilan himoyalanmoqda")


# Test qilamiz
w = Warrior("Thor", 100, "Hammer")
m = Mage("Merlin", 80, "Fireball")

w.attack()   # Warrior Thor Hammer bilan hujum qildi
w.defend()   # Warrior Thor himoyalanmoqda

m.attack()   # Mage Merlin Fireball sehr ishlatdi
m.defend()   # Mage Merlin sehr bilan himoyalanmoqda

