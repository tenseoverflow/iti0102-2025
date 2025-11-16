"""Adventurers."""

import random


def roll_dice(sides: int):
    """
    Return a random integer between 1 and the number of sides, inclusive.

    Args:
        sides (int): The number of sides on the die.

    Returns:
        int: A random integer from 1 to sides.
    """
    return random.randint(1, sides)


class Enemy:
    """Represent an enemy. DO NOT CHANGE THIS CLASS."""

    def __init__(self, name: str, level: int):
        """_summary.

        :param str name: _description_.
        :param int level: _description_.
        """
        self.name = name
        self.level = level
        self.health = self.level * 3

    def take_damage(self, damage: int):
        """Process damage taken by enemy."""
        self.health -= damage
        if self.health <= 0:
            print(f"Poof! Defeated {self.name}.")

    def get_health(self):
        """Get the current health value of enemy."""
        return self.health

    def get_name(self):
        """Get the name of this enemy."""
        return self.name


class Adventurer:
    """Represent a basic adventurer. DO NOT CHANGE THIS CLASS."""

    def __init__(self, name: str, level: int):
        """_summary_.

        :param str name: _description_.
        :param int level: _description_.
        """
        self.name = name
        self.level = level

    def attack(self, enemy: Enemy) -> int:
        """
        Attack an enemy and deal damage to it.

        Args:
            enemy (Enemy): The enemy being attacked.

        Returns:
            int: Damage of the attack.
        """
        damage = roll_dice(2)
        enemy.take_damage(damage)
        return damage

    def level_up(self):
        """Increase level of adventurer."""
        self.level += 1

    def get_level(self):
        """Get level of the adventurer."""
        return self.level

    def __repr__(self):
        """Represent adventurer as a string."""
        return f"{self.name}, Level: {self.level}"


class Warrior(Adventurer):
    """Represents a warrior."""

    def attack(self, enemy: Enemy) -> int:
        """Rünnakud on tugevamad."""
        damage = roll_dice(8) + self.level
        enemy.take_damage(damage)
        return damage


class Wizard(Adventurer):
    """Represents a wizard."""

    def __init__(self, name: str, level: int):
        """_summary_.

        :param str name: _description_.
        :param int level: _description_.
        """
        super().__init__(name, level)
        self.name = name
        self.level = level
        self.loitsud = level

    def attack(self, enemy: Enemy) -> int:
        """Nii palju loitse, kui on leveleid."""
        damage = self.loitsud + 10 if self.loitsud > 0 else 0
        self.loitsud -= 1 if self.loitsud > 0 else 0
        enemy.take_damage(damage)
        return damage

    def level_up(self):
        """Iga leveli alguses on võluril nii palju loitse, kui tal on leveleid."""
        super().level_up()
        self.loitsud = self.level

    def get_remaining_spells(self) -> int:
        """Tagasta ülejäänud loitsude arv."""
        return self.loitsud


if __name__ == "__main__":
    print("Let's make 2 new characters!")
    warrior = Warrior("Arthur", 2)
    wizard = Wizard("Gandalf", 1)
    print(warrior)  # Arthur, Level: 2
    print(wizard)  # Gandalf, Level 1
    print(" ")

    print("Now let's make them fight an enemy.")
    slime = Enemy("Slime", 1)
    print(warrior.attack(slime))  # 3 - 10. Should always defeat the slime
    print(" ")

    print("Oh no! Ogres!")
    ogre1 = Enemy("Ogre", 3)
    ogre2 = Enemy("Ogre", 3)
    print(wizard.attack(ogre1))  # 11. Should always defeat the ogre
    print(wizard.attack(ogre2))  # 0. Wizards are weak without spells
    print(" ")
