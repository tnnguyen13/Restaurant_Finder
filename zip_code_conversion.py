# converting zip code to latitude and longitude to query in Google Places
import pgeocode

def converter(zip_code: int) -> None:
    nomi = pgeocode.Nominatim('us')
    query = nomi.query_postal_code(zip_code)
    data = (query['latitude'], query['longitude'])
    print(data)
    return data

if __name__ == '__main__':
    converter(95125)