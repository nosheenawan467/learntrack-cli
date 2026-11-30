
from src.db import get_connection
from src.cli import main_menu


def main():
    connection = get_connection()

    if connection is None:
        print("Unable to connect to LearnTrack database.")
        return

    connection.close()
    print("Welcome to LearnTrack – Personal Learning Manager!")

    main_menu()


if __name__ == "__main__":
    main()
