# main for cli input/output

import time
from zip_code_check import check_zip_format
from food_category import food_validity, food_types
from google_maps_api import find_restaurants

while True:
    print(f'Hello, welcome to the restaurant generator!\n')
    print(f"If you would like to read a description of how the program works, please type 'Help'.\n")
    print(f"If you did not mean to use this, please type '2', and the program will exit.\n")

    choice = input('Your choice (or press Enter to continue): ')

    if choice.lower() == 'help':
        print('manual')
        continue
    if choice == '2':
        print(f'Thanks for trying it out, hope you try this again later!')
        break

    # zip code
    while True:
        zip_code = input("Please enter a U.S. zip code (Five digits only!): ")
        if zip_code == '2':
            print(f'Thanks for trying it out, hope you try this again later!')
            exit()
        elif check_zip_format(zip_code):
            break
        else:
            print("Not a valid zip code, please try again.\n")

    # food type + sanity check to ensure a valid food type
    while True:
        food_type = input('Please enter the type of food you are interested in (type "help" if you need examples!): ')
        if food_validity(food_type.lower()):
            food_type = food_types[food_type]
            break
        elif food_type.lower() == "help":
            print(f'Here are the food types to pick from:')
            for key in food_types:
                print(f'{key}')
        else: 
            print("Not a valid food type, please try again.\n")


    print(f'\n[HOLD] Finding {food_type} in your zip code of {zip_code}\n')
    time.sleep(3)
    results = find_restaurants(zip_code, food_type)
    print(results)
    print(f'[HOLD] Found some restaurants! Let me rank them for you...\n')
    time.sleep(3)

