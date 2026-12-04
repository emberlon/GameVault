
import json
from pathlib import Path

from models.game import Game
from data_structures.linked_list import LinkedList
from data_structures.hash_table import HashTable
from algorithms.insertion_sort import insertion_sort


SAVE_FILE = Path(__file__).parent / "games.json"

game_collection = LinkedList()
game_lookup = HashTable()


def save_collection():
    """Save the current game collection to a JSON file."""

    games = []

    for game in game_collection:
        games.append({
            "title": game.title,
            "platform": game.platform,
            "genre": game.genre,
            "release_year": game.release_year,
            "completed": game.completed
        })

    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(games, file, indent=4)

        print("Collection saved successfully!")

    except OSError as error:
        print(f"Unable to save collection: {error}")


def load_collection():
    """Load the saved game collection from the JSON file."""

    global game_collection, game_lookup

    if not SAVE_FILE.exists():
        print("No saved collection found. Starting fresh.")
        return

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            games = json.load(file)

        if not isinstance(games, list):
            raise ValueError("Save file must contain a list of games.")

        loaded_count = 0

        for entry in games:
            game = Game(
                title=entry["title"],
                platform=entry["platform"],
                genre=entry["genre"],
                release_year=int(entry["release_year"]),
                completed=entry.get("completed", False)
            )

            game_collection.append(game)
            game_lookup.insert(game.title, game)
            loaded_count += 1

        print(f"Loaded {loaded_count} game(s) from saved collection.")

    except (
        OSError,
        json.JSONDecodeError,
        KeyError,
        TypeError,
        ValueError
    ) as error:
        print(f"Unable to load saved collection: {error}")


def add_game():
    """Add a new game to the collection."""

    print("\n--- Add a Game ---")

    try:
        title = input("Game title: ").strip()

        if not title:
            print("Game title cannot be empty.")
            return

        if game_lookup.get(title) is not None:
            print("That game is already in your collection.")
            return

        platform = input("Platform: ").strip()
        genre = input("Genre: ").strip()
        year = int(input("Release year: "))
        completed = input("Completed? (y/n): ").strip().lower() == "y"

        game = Game(title, platform, genre, year, completed)

        game_collection.append(game)
        game_lookup.insert(game.title, game)

        print(f"\n{game.title} added successfully!")

        save_collection()

    except ValueError as error:
        print(f"Invalid input: {error}")


def display_games():
    """Display all games in the collection."""

    print("\n--- Your Game Collection ---")

    games = game_collection.to_list()

    if not games:
        print("Your collection is empty.")
        return

    for number, game in enumerate(games, start=1):
        print(f"\n{number}. {game.title}")
        print(f"   Platform: {game.platform}")
        print(f"   Genre: {game.genre}")
        print(f"   Release Year: {game.release_year}")
        print(f"   Completed: {'Yes' if game.completed else 'No'}")

    print(f"\nTotal games: {len(games)}")


def search_game():
    """Search for a game by title."""

    print("\n--- Search for a Game ---")

    title = input("Enter game title: ").strip()
    game = game_lookup.get(title)

    if game:
        print(f"\nFound: {game}")
    else:
        print("Game not found.")


def remove_game():
    """Remove a game from the collection."""

    print("\n--- Remove a Game ---")

    title = input("Enter game title: ").strip()
    game = game_lookup.get(title)

    if game:
        game_collection.remove(game)
        game_lookup.remove(title)

        print(f"{game.title} removed successfully!")

        save_collection()

    else:
        print("Game not found.")


def sort_games():
    """Sort the collection using insertion sort."""

    print("\n--- Sort Game Collection ---")

    if game_collection.is_empty():
        print("Your collection is empty.")
        return

    print("1. Sort by title")
    print("2. Sort by release year")

    choice = input("Choose a sorting method: ").strip()

    if choice == "1":
        sorted_games = insertion_sort(
            game_collection.to_list(),
            key=lambda game: game.title.casefold()
        )

    elif choice == "2":
        sorted_games = insertion_sort(
            game_collection.to_list(),
            key=lambda game: game.release_year
        )

    else:
        print("Invalid selection.")
        return

    print("\n--- Sorted Collection ---")

    for number, game in enumerate(sorted_games, start=1):
        print(f"{number}. {game}")


def main():
    """Run the GameVault application."""

    load_collection()

    actions = {
        "1": add_game,
        "2": display_games,
        "3": search_game,
        "4": remove_game,
        "5": sort_games
    }

    while True:
        print("\n" + "=" * 35)
        print("          GAMEVAULT")
        print("=" * 35)
        print("1. Add a Game")
        print("2. View Collection")
        print("3. Search for a Game")
        print("4. Remove a Game")
        print("5. Sort Collection")
        print("6. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "6":
            print("\nThanks for using GameVault!")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print("\nInvalid selection. Please try again.")


if __name__ == "__main__":
    main()
