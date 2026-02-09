import google_maps_api
import os
from dotenv import load_dotenv
from zip_code_conversion import converter
import requests

def find_restaurants(zip_code: int, food_type: str) -> dict:
    load_dotenv()
    api_key = os.getenv('GOOGLE_API_KEY')
    lat_lon = converter(zip_code)

    url = "https://places.googleapis.com/v1/places:searchNearby"


    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": (
            "places.id,"
            "places.displayName,"
            "places.rating,"
            "places.formattedAddress"
        )
    }

    payload = {
        "includedTypes": [food_type],
        "maxResultCount": 5,
        "locationRestriction": {
            "circle": {
                "center": {
                    "latitude": lat_lon[0],
                    "longitude": lat_lon[1]
                },
                "radius": 10000
            }
        },
        "maxResultCount": 10
    }

    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()

    places = response.json().get("places", [])

    # Sort by rating (highest first)
    places_sorted = sorted(
        places,
        key=lambda p: p.get("rating", 0),
        reverse=True
    )

    results = []
    for place in places_sorted[:5]:
        results.append({
            "name": place["displayName"]["text"],
            "rating": place.get("rating", None),
            "address": place.get("formattedAddress", None)
        })
    
    print(zip_code, food_type, results)

    # return a dict
    return {
        "zip_code": zip_code,
        "food_type": food_type,
        "results": results
    }



if __name__ == '__main__':
    find_restaurants('95125', 'chinese_restaurant')