def help() -> None:
    file_name = "help.txt"
    with open(file_name, 'r') as f:
        content = f.read()
        print(content)