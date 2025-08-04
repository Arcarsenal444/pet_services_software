
"""
pet services software project
validations.py
@author: arcarsenal444
Date Created: February 26, 2024
"""

import multipledispatch


class Validations(object):
    """Using multipledispatch to overload Python's
    validate() method which combines strings to accept more than
    1 argument and arguments of different types.

    Returns:
        string: formatted string
    """

    @multipledispatch.dispatch(int, str)
    def validate(self, a, b):
        """inputs an int data type and validates to ensure it is > 0"""
        while True:
            try:
                print('Please enter', b, ":")
                a = int(input())
                if a <= 0:
                    raise Exception
                else:
                    break
            except ValueError:
                print('You must enter a real number for the', b, ".")
            except Exception:
                print('You should enter a value that is at least 0.')
        return a

    @multipledispatch.dispatch(float, str)
    def validate(self, a, b):
        """inputs a float data type and validates to ensure it is > 0"""
        while True:
            try:
                print('Please enter', b, ":")
                a = float(input())
                if a <= 0.0:
                    raise Exception
                else:
                    break
            except ValueError:
                print('You must enter a real number for the', b, ":")
            except Exception:
                print('You should enter a value that is at least 0.0.')
        return a
