GameVault

GameVault is a Python application for organizing and tracking a personal video game collection. It provides a graphical interface for managing games, searching the collection, tracking completion status, and viewing collection statistics.

Developed as a final project for Data Structures.

FEATURES

- Add new games to the collection.
- Edit existing game information.
- Remove games from the collection.
- Search games by title.
- Track each game's platform, genre, release year, and completion status.
- View collection statistics, including total games, completed games, and platforms.
- Save and load collection data using JSON.
- Manage the collection through either a command-line interface or a graphical interface.

DATA STRUCTURES AND ALGORITHM

Linked List:
Serves as the primary storage structure for the game collection. Supports adding, removing, and retrieving game records.

Hash Table:
Indexes games by title for efficient lookup. Uses case-insensitive title keys and stores references to the same Game objects held in the linked list.

Insertion Sort:
Custom sorting algorithm implemented in algorithms/insertion_sort.py. Sorts collection data using a specified key.

PROJECT STRUCTURE

GameVault/
|-- README.md
|-- main.py
|-- gui.py
|-- games.json
|-- models/
|   |-- __init__.py
|   |-- game.py
|-- data_structures/
|   |-- __init__.py
|   |-- linked_list.py
|   |-- hash_table.py
|-- algorithms/
|   |-- __init__.py
|   |-- insertion_sort.py
|-- tests/
    |-- __init__.py
    |-- test_game.py
    |-- test_linked_list.py
    |-- test_hash_table.py
    |-- test_insertion_sort.py

REQUIREMENTS

- Python 3.10 or newer.
- Tkinter, included with most standard Python installations.
- No third-party Python packages required.

RUNNING GAMEVAULT

Run commands from the project root directory.

Graphical Interface:
python gui.py

Command-Line Interface:
python main.py

Both interfaces use the same underlying data structures and JSON save file.

SAVING AND LOADING DATA

GameVault automatically saves collection data to games.json in the project directory.

The collection is loaded when the application starts, allowing game information to persist between sessions.

RUNNING TESTS

Run the unit test suite from the project root:

python -m unittest discover -s tests -v

The tests cover the game model, linked list, hash table, and insertion sort implementation.

PROJECT STATUS

Complete: Data Structures Final Project

The project includes the core game model, custom data structures, insertion sort algorithm, JSON persistence, unit tests, and graphical user interface.

The graphical interface builds on the original command-line application while continuing to use the project's custom data structures.

Created for a Data Structures course final project.