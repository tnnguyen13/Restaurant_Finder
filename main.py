# main for cli input/output

import time
from zip_code_check import check_zip_format
from food_category import food_validity, food_types
from google_maps_api import find_restaurants
import json
from help import help

while True:
    print(f'Hello, welcome to the restaurant generator!\n')
    print(f"If you would like to read a description of how the program works, please type 'Help'.\n")
    print(f"If you did not mean to use this, please type '2', and the program will exit.\n")

    choice = input('Your choice (or press Enter to continue): ')

    if choice.lower() == 'help':
        help()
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
            food_type = food_types[food_type.lower()]
            break
        elif food_type.lower() == "help":
            print(f'Here are the food types to pick from:')
            for key in food_types:
                print(f'{key}')
        else: 
            print("Not a valid food type, please try again.\n")


    print(f'\n[HOLD] Finding {food_type} in your zip code of {zip_code}\n')
    time.sleep(2)
    results = find_restaurants(zip_code, food_type)
    print(f'[HOLD] Found some restaurants! Let me rank them for you...\n')
    time.sleep(2)
    print(f'Here are the top restaurants that we found: ')
    for idx, restaurant in enumerate(results["results"], start=1):
        name = restaurant.get("name", "N/A")
        rating = restaurant.get("rating", "N/A")
        address = restaurant.get("address", "N/A")
        print(f"{name} | {rating} | {address} ")

    json_file = input(f'Would you like to save this to a json? (y/n): ')
    if json_file.lower() == 'y':
        filename = f'restaurants_{zip_code}_{food_type}.json'
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\nResults saved to {filename}\n")

    repeat = input("Do you want to try again? (y/n): ")
    if repeat.lower() == 'n':
        print(f'Thanks for trying it out, hope you try this again later!')
        break



