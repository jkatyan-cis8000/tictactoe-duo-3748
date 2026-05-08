# Tic-Tac-Toe Architecture

## Overview
This document describes the modular architecture of the Tic-Tac-Toe game implementation.

## Modules

### 1. Game Core (`game.py`)
**Responsibility:** Encapsulates the core game logic - board state, move validation, win/draw detection.

**Public Interfaces:**
- `Game` class:
  - `__init__()` - Initialize empty 3x3 board, set current player to 'X'
  - `make_move(row, col)` - Attempt to place current player's mark at position
  - `get_board()` - Return current board state
  - `get_current_player()` - Return current player ('X' or 'O')
  - `check_winner()` - Return winning player ('X', 'O') or None
  - `is_draw()` - Return True if board is full with no winner
  - `is_game_over()` - Return True if game ended (win or draw)

**Dependencies:** None

### 2. User Interface (`ui.py`)
**Responsibility:** Handles user interaction - displays board, prompts for moves, shows results.

**Public Interfaces:**
- `display_board(board)` - Print current board state to console
- `get_player_input(player)` - Prompt player for move, return validated (row, col)
- `display_winner(winner)` - Show winning message
- `display_draw()` - Show draw message
- `play_again()` - Ask if players want another game

**Dependencies:** `game.py` (for Game class)

### 3. Main Entry Point (`main.py`)
**Responsibility:** Coordinates game flow, manages game loop, handles game restarts.

**Public Interfaces:**
- `main()` - Entry point that initializes game, runs game loop, handles restarts

**Dependencies:** `game.py`, `ui.py`

## File Ownership
- `game.py` - Core logic module
- `ui.py` - User interface module
- `main.py` - Application entry point

## Workflow
1. `main.py` imports and uses `Game` from `game.py` and UI functions from `ui.py`
2. Game loop continues while game is not over
3. After game ends, ask to play again
