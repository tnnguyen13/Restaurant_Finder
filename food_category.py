# checks the validity of the food type

food_types = {'american',
              'italian',
              'mexican',
              'chinese',
              'japanese',
              'thai',
              'mediterranean',
              'greek',
              'indian',
              'french',
              'caribbean',
              'cajun',
              'steak',
              'seafood',
              'pizza',
              'sushi',
              'fish',
              'bbq',
              'vegan',
              'coffee',
              'bakery',
              'burger',
              'buffet',
              'ramen'}

def food_validity(food: str) -> bool:
    return True if food in food_types else False

if __name__ == '__main__':
    food_validity('asdf')