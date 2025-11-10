## War Game Enhanced

A simple Python implementation of the classic “War” card game. The project consists of core classes for cards, players, decks, rounds, and a game manager, with an entrypoint to run a full game.

### Requirements
- Python 3.8+ (recommended: Python 3.10+)

### Run
You can run the game directly:

```bash
python3 runner.py
```

Or use the provided Makefile:

```bash
make run
```

### Clean
Remove Python bytecode caches:

```bash
make clean
```

### Project Structure
- `runner.py`: Program entrypoint to start a game
- `game_manager.py`: Orchestrates the overall game flow
- `round.py`: Handles the logic for a single round
- `deck.py`: Creates and manages a deck of cards
- `card.py`: Card representation (rank, suit, comparisons)
- `player.py`: Player state and actions
- `constants.py`: Project-wide constants

