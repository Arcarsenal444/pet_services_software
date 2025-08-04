
"""
pet services software project
services.py
@author: arcarsenal444
Date Created: February 26, 2024
This file tracks the offered services
"""

from pets import Pets
from prices import Prices
from datetime import datetime, timedelta


class Services(object):
    """
    The Services class simulates a services roster.
    """

    def __init__(self, service, price_obj):
        """
        Initializes the services account object.
        """
        self.service = service
        self.price_obj = price_obj.from_file()
        # time_now = str(datetime.now())
        # delta = str(timedelta(days=7))
        time_now = datetime.now()
        delta = timedelta(days=7)
        obj_appointment = time_now + delta
        str_appointment = str(obj_appointment)
        self.appointment = str_appointment

    def find_price(self):
        price = 0
        for line in self.price_obj:
            if line[0] == "BNB":
                price = line[1]
            else:
                price = line[1]
        return price

    # instance method
    def display_results(self):
        print(f'{"Service":20s} {self.service:>30s}')
        print(f'{"Appointment":20s} {self.appointment:>30}')
        print(f'{"Price":20s} {self.find_price():>30}')
