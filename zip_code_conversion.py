# converting zip code to latitude and longitude to query in Google Places
import pgeocode

def converter(zip_code: int) -> tuple:
    # setting country to US
    nomi = pgeocode.Nominatim('us')

    # query provides a pgeocode customized dataframe
    query = nomi.query_postal_code(zip_code)
    # sorting for latitude and longitude only
    data = (query['latitude'], query['longitude'])
    return data

if __name__ == '__main__':
    converter(95125)