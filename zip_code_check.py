import zipcodes

def check_zip_format(entry: str) -> bool:

    # check if entry is five digits or not
    if len(entry) == 5:
        is_valid = zipcodes.is_real(entry)
        if is_valid == True:
            # print(f'Valid zip code!')
            return True

        else:
            # print(f'Not a valid zip code.')
            return False
    else:
        return False
        
if __name__ == '__main__':
    check_zip_format('asdf')
    