# main for cli input/output

import time
from zip_code_check import check_zip_format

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
        if check_zip_format(zip_code):
            break
        else:
            print("Not a valid zip code, please try again.\n")

    food_type = input('Please enter the type of food you are interested in: ')

    # run food type check to ensure valid

    print(f'[HOLD] Finding {food_type} in your zip code of {zip_code}\n')
    time.sleep(3)
    print(f'[HOLD] Found some restaurants! Let me rank them for you...\n')
    time.sleep(3)

