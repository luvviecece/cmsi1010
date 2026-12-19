# Pset 3: Classes and Poker

This assignment practices classes and a poker game built from multiple files.

# Files

- classes_cardio.py: Rectangle, Circle, Song, and Playlist exercises.
- cards.py: card objects, decks, dealing, and poker-hand classification.
- cards_test.py: tests for the card module.
- poker_game.py: an interactive game for 2 to 10 players.

# Tests

From this folder, run:

```bash
python -m pytest classes_cardio.py cards_test.py
```

## Revisions (Post-Review)

- Completed `Rectangle`, `Circle`, `Song`, and `Playlist` in `classes_cardio.py` and fixed syntax/whitespace issues so `pytest` collects and passes all tests.
- Updated `poker_game.py` to use `deal` and `poker_classification` from `cards.py`, removed the redundant deck-size guard, and cleaned up prompt spacing, comments, and string prefixes.
- Verified with `python -m pytest classes_cardio.py cards_test.py` and `python -m py_compile poker_game.py`.
