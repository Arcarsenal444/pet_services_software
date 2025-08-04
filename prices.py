
"""
pet services software project
prices.py
@author: arcarsenal444
Date Created: February 26, 2024
This file tracks the prices of various services
"""

import csv


class Prices(object):
    """
    The Prices class simulates a price account.
    """

    def __init__(self):
        """
        Initializes the price account object.
        """

        self.prices_list = []

    # Class Methods are most often used as an alternate constructor
    @classmethod
    def from_file(self):
        with open("prices_file.txt", newline='') as prices_file:
            prices_reader = csv.reader(prices_file, delimiter=',')
            self.prices_list = [row for row in prices_reader]
        # print(self.prices_list)
        for row in range(0, len(self.prices_list)):
            self.prices_list[row][1] = float(self.prices_list[row][1])
        return self.prices_list

    # instance method
    def __str__(self):
        """Returns a string representing the prices object
        """
        return self.prices_list
