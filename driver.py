
"""
pet services software project
driver.py
@author: arcarsenal444
Date Created: February 28, 2024
This script functions as a driver for the pet services classes
and operates the entirety of the software
"""


from pets import Pets
from prices import Prices
from services import Services
from validations import Validations


def main():
    pets_list = []
    choice = ""
    service_choice = ""
    name = ""
    age = 0
    weight = 0.0
    type_1 = ""
    services_list = []
    price_obj = Prices()

    print('Welcome to the Pet Services System')
    while choice.upper() != 'Q':
        menu_string = 'Please choose from the following menu: \
        \nEnter F to retrieve data from a pet file. \
        \nEnter D to enter data for a pet. \
        \nEnter B to book a service for a pet. \
        \nEnter P to print a list of pets. \
        \nEnter S to print a list of pet services for the day. \
        \nEnter Q to Quit.'
        valid_choices = ['F', 'D', 'B', 'P', 'S', 'Q']
        choice = input_menu_choice(menu_string, valid_choices)

        if choice.upper() == 'F':
            read_from_file(pets_list)
        elif choice.upper() == 'D':
            add_pet(pets_list, name, age, weight, type_1)
        elif choice.upper() == 'B':
            book_service(pets_list, service_choice, price_obj, services_list)
        elif choice.upper() == 'P':
            display_pets_list(pets_list)
        elif choice.upper() == 'S':
            display_service_list(services_list)
        else:
            print('Thank you for entrusting your pet with us!')


def input_menu_choice(menu_string, valid_choices):
    print(menu_string)
    # Get the user's choice
    choice = input()

    # Validate the choice. Notice the function calls itself thus
    # recursion is being used until the condition of a valid choice is met.
    while choice.upper() not in valid_choices:
        print('Invalid Choice.')
        choice = input_menu_choice(menu_string, valid_choices)
    return choice


def read_from_file(pets_list):
    """Creates pet accounts from an external text file"""
    print("Reading Data From File")
    pet_file = open('pet_file.txt', 'r')
    for line in pet_file:
        my_pet = Pets.from_file(line)
        print(my_pet.name)  # print name attribute
        print(my_pet.age)  # print age attribute
        print(my_pet.weight)  # print weight attribute
        print(my_pet.type_1)  # print type_1 attribute
        pets_list.append(my_pet)
    print("Finished Reading Records")


def add_pet(pets_list, name, age, weight, type_1):
    """Manually adds a pet account"""
    name = input("Input the pet's name: ")
    int_and_string = Validations()
    age = int_and_string.validate(age, "age")
    float_and_string = Validations()
    weight = float_and_string.validate(weight, "weight")
    type_1 = input("Enter pet type either dog or cat: ")
    if type_1.upper() != "DOG" and type_1.upper() != "CAT":
        type_1 = input("Please enter dog or cat: ")
    pet_obj = Pets(name, age, weight, type_1)
    pets_list.append(pet_obj)


def book_service(pets_list, service_choice, price_obj, services_list):
    """Books a pet service"""
    while service_choice.upper() != 'R':
        services_menu_string = 'Please choose from the following menu: \
        \nEnter BNB to book a bath and brush. \
        \nEnter BNH to book a bath and haircut. \
        \nR to return to the main menu.'
        services_valid_choices = ['BNB', 'BNH', 'R']
        service_choice = input_menu_choice(services_menu_string,
                                           services_valid_choices)
        if service_choice.upper() == 'BNB':
            process_bnb(pets_list, service_choice, price_obj, services_list)
        elif service_choice.upper() == 'BNH':
            process_bnh(pets_list, service_choice, price_obj, services_list)


def find_a_pet(name, pets_list):
    the_account = [acct for acct in pets_list if acct.name == name]
    if the_account:
        return the_account
    else:
        return "Pet Not Found"


def process_bnb(pets_list, service_choice, price_obj, services_list):
    name = input("Please enter the pet's name: ")
    the_pet = find_a_pet(name, pets_list)
    # print(the_pet)
    if the_pet:
        service_obj = Services(service_choice, price_obj)
        service_obj.display_results()
        services_list.append(service_obj)
    else:
        print("Pet Not Found")


def process_bnh(pets_list, service_choice, price_obj, services_list):
    name = input("Please enter the pet's name: ")
    the_pet = find_a_pet(name, pets_list)
    print(the_pet)
    if the_pet:
        service_obj = Services(service_choice, price_obj)
        service_obj.display_results()
        services_list.append(service_obj)
    else:
        print("Pet Not Found")


def display_pets_list(pets_list):
    print("===========================================")
    print(f'{Pets.banner:^40s}')
    for item in pets_list:
        print("===========================================")
        item.display_results()
        print("===========================================")


def display_service_list(services_list):
    print("===========================================")
    for item in services_list:
        print("===========================================")
        item.display_results()
        print("===========================================")


if __name__ == '__main__':
    main()
