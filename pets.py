
"""
pet services software project
pets.py
@author: arcarsenal444
Date Created: February 26, 2024
This file creates the pet class
"""

import emoji


class Pets(object):
    """
    The Pets class simulates a pet account.
    """

    banner = "Best Pets Vets ❤️ your pet like our own! 😁"

    def __init__(self, name, age, weight, type_1):
        """
        Initializes the pet account object.

        Args:
            name (string): pet's name
            age (int): pet's age
            weight (float): pet's weight
            type_1 (string): cat or dog
        """
        self.name = name
        self.age = age
        self.weight = weight
        self.type_1 = type_1

    # Class Methods are most often used as an alternate constructor
    @classmethod
    def from_file(cls, pet_info):
        name, age, weight, type_1 = pet_info.split(',')
        print(name, age, weight, type_1)  # To see what I have
        weight = float(weight)
        return Pets(name, age, weight, type_1)

    # instance method
    def display_results(self):
        print(f'{Pets.banner:^40s}')  # Class Attribute
        print(f'{"Name":20s} {self.name:>20s}')
        print(f'{"Age":20s} {self.age:>20}')
        print(f'{"Weight":20s} {self.weight:>20.1f}')
        print(f'{"Type":20s} {self.type_1:>20s}')
