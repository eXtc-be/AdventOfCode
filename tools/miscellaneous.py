# miscellaneous.py - some tools to be used by other programs


import os


def clear() -> None:
    os.system('cls' if os.name == 'nt' else 'clear') if not os.environ.get('CHARM') else print('-' * 100)


if __name__ == "__main__":
    pass
