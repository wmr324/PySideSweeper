# 💣 Minesweeper — Python GUI Application

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Tests](https://img.shields.io/badge/Tests-pytest-orange?logo=pytest)
![Coverage](https://img.shields.io/badge/Coverage-≥90%25-brightgreen)
![Packaging](https://img.shields.io/badge/Packaging-PyInstaller-purple)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

> A classic Minesweeper game implemented in Python with a graphical user interface, built following
> modern software engineering principles — SOLID, DRY, and POLA — with strict separation of concerns
> across all application layers.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Architecture](#architecture)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Deployment & Packaging](#deployment--packaging)
- [Future Improvements](#future-improvements)
- [Version Control](#version-control)
- [License](#license)

---

## Overview

This project is a fully functional implementation of the classic **Minesweeper** game, developed as
a university software engineering assignment. The primary objective was to produce a maintainable,
well-structured codebase that demonstrates professional development practices, including modular
architecture, unit testing, robust error handling, and packaging preparation.

The application is written entirely in **Python** and uses the built-in **Tkinter** library for its
graphical user interface. The game logic layer is completely decoupled from the presentation layer,
making each module independently testable and easy to extend.

---

## Features

- **Classic Minesweeper gameplay** — faithful recreation of the original rules and mechanics
- **Hidden mine grid** — mines are randomly placed at the start of each new game
- **Cell revealing** — left-click to reveal a cell; safe cells display adjacent mine counts
- **Mine flagging** — right-click to place or remove a flag on a suspected mine
- **Win / Lose detection** — the game correctly evaluates and announces both end conditions
- **New game / restart** — start a fresh game at any time without restarting the application
- **Difficulty levels** — Beginner (9×9), Intermediate (16×16), and Expert (30×16) configurations
- **Input validation & error handling** — all interactions and internal state transitions are validated

---

## Project Structure

The project follows a **modular architecture** that separates responsibilities into four distinct
layers: UI, game logic, utilities, and tests. No layer depends on layers above it.

```
minesweeper/
│
├── main.py                    # Application entry point
├── README.md                  # Project documentation
├── requirements.txt           # Project dependencies
│
├── game/                      # Business logic layer
│   ├── __init__.py
│   ├── board.py               # Board initialisation and mine placement
│   ├── cell.py                # Cell data model (revealed, flagged, value)
│   ├── game_engine.py         # Core rules: reveal logic, win/lose conditions
│   └── difficulty.py          # Difficulty level definitions and configuration
│
├── ui/                        # User interface layer (Tkinter GUI)
│   ├── __init__.py
│   ├── app.py                 # Root application window and layout management
│   ├── board_view.py          # Visual grid rendering and cell button management
│   ├── status_bar.py          # Mine counter, timer, and game status display
│   └── dialogs.py             # Win/Lose pop-ups and new game dialogs
│
├── utils/                     # Utility / helper layer
│   ├── __init__.py
│   ├── timer.py               # Game timer logic
│   ├── validator.py           # Input validation helpers
│   └── constants.py           # Global constants (colours, sizes, defaults)
│
├── tests/                     # Unit test suite
│   ├── __init__.py
│   ├── test_board.py          # Tests for board initialisation and mine placement
│   ├── test_cell.py           # Tests for cell state transitions
│   ├── test_game_engine.py    # Tests for reveal logic and win/lose conditions
│   └── test_validator.py      # Tests for input validation utilities
│
└── assets/                    # Static resources
    ├── icon.ico               # Application window icon
    └── images/                # Optional image assets (flags, mines, digits)
```

---

## Architecture

The application is built on a **three-layer modular architecture** that enforces a strict separation
of concerns, in line with the Single Responsibility Principle from SOLID.

```
┌──────────────────────────────────────────┐
│            UI Layer  (ui/)               │
│  Tkinter windows · grid rendering        │
│  buttons · dialogs · status bar          │
└───────────────────┬──────────────────────┘
                    │  calls
┌───────────────────▼──────────────────────┐
│       Game Logic Layer  (game/)          │
│  Board state · mine placement            │
│  reveal rules · win/lose detection       │
└───────────────────┬──────────────────────┘
                    │  uses
┌───────────────────▼──────────────────────┐
│     Utility / Helper Layer  (utils/)     │
│  Timer · constants · validators          │
└──────────────────────────────────────────┘
```

### Design Principles Applied

| Principle | Application |
|-----------|-------------|
| **SRP** — Single Responsibility | Each class has one clearly defined responsibility. `Board` manages grid state; `GameEngine` applies game rules; `BoardView` handles rendering. |
| **OCP** — Open / Closed | Difficulty levels are defined as data objects. New difficulties can be added without modifying existing logic. |
| **LSP** — Liskov Substitution | UI components extend base Tkinter widgets without altering their expected behaviour or contract. |
| **ISP** — Interface Segregation | The UI and logic layers communicate through narrow, purpose-specific method calls rather than wide interfaces. |
| **DIP** — Dependency Inversion | The UI layer depends on game logic abstractions rather than concrete implementations. |
| **DRY** — Don't Repeat Yourself | Shared constants, colour definitions, and repeated validation logic are centralised in `utils/`. |
| **POLA** — Principle of Least Astonishment | Public methods do exactly what their names imply; no hidden side effects or unexpected state mutations. |

---

## Technologies Used

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.10+ | Core programming language |
| **Tkinter** | stdlib | Built-in GUI framework for the graphical interface |
| **pytest** | 8.x | Unit testing framework |
| **pytest-cov** | 5.x | Test coverage measurement and reporting |
| **pytest-mock** | 3.x | Mocking utilities for isolated unit tests |
| **pylint** | 3.x | Static code analysis and quality enforcement |
| **black** | 24.x | Automatic code formatter (PEP 8 compliant) |
| **isort** | 5.x | Automatic import sorting |
| **pycodestyle** | 2.x | PEP 8 style compliance checker |
| **PyInstaller** | 6.x | Packaging into a standalone distributable executable |
| **Git / GitHub** | — | Version control and remote source code hosting |

> **Note:** Tkinter is included in the Python standard library and does not require a separate
> installation on most systems. On some Linux distributions it may need to be installed separately:
> `sudo apt install python3-tk`.

---

## Installation

### Prerequisites

- Python **3.10 or higher** → [python.org/downloads](https://www.python.org/downloads/)
- `pip` package manager (bundled with Python)
- Git → [git-scm.com](https://git-scm.com/)

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/minesweeper.git
cd minesweeper
```

**2. Create and activate a virtual environment** *(recommended)*

```bash
# Create the environment
python -m venv venv

# Activate on macOS / Linux
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
python main.py
```

The game window opens immediately. Use the menu bar to select a difficulty or start a new game.

### Controls

| Action | Input |
|--------|-------|
| Reveal a cell | Left-click |
| Place / remove a flag | Right-click |
| New game | Menu → Game → New Game |
| Change difficulty | Menu → Game → Difficulty |
| Quit | Menu → Game → Quit |

---

## Testing

The project includes a unit test suite that covers all key functions across the game logic and
utility layers. Tests are written with **pytest** and mirror the source module structure.

### Run all tests

```bash
pytest
```

### Run with verbose output

```bash
pytest -v
```

### Run with coverage report

```bash
pytest --cov=game --cov=utils --cov-report=term-missing
```

### Generate an HTML coverage report

```bash
pytest --cov=game --cov=utils --cov-report=html
# Open htmlcov/index.html in a browser
```

### Coverage targets

| Module | Target |
|--------|--------|
| `game/board.py` | ≥ 90 % |
| `game/cell.py` | ≥ 95 % |
| `game/game_engine.py` | ≥ 90 % |
| `utils/validator.py` | ≥ 95 % |

---

## Deployment & Packaging

**PyInstaller** is used to package the application into a single standalone executable that can be
distributed and run on a target machine without a Python installation.

### Build a single-file executable

```bash
pyinstaller --onefile --windowed --icon=assets/icon.ico --name=Minesweeper main.py
```

| Flag | Purpose |
|------|---------|
| `--onefile` | Bundles everything into one executable file |
| `--windowed` | Suppresses the console window on Windows and macOS |
| `--icon` | Sets the application icon |
| `--name` | Sets the output executable name |

The built executable is placed in the `dist/` directory:

```
dist/
├── Minesweeper          # Linux / macOS
└── Minesweeper.exe      # Windows
```

### Clean build artefacts

```bash
rm -rf build/ dist/ *.spec
```

---

## Future Improvements

The following enhancements are identified as candidates for future development iterations:

- **Custom board configuration** — allow users to specify arbitrary grid dimensions and mine counts
- **Persistent high-score leaderboard** — record and display best completion times per difficulty
- **Cascade reveal animation** — smooth animated flood-fill for a more polished user experience
- **Theme support** — switchable dark and light colour schemes for improved accessibility
- **Replay and undo** — step backward through moves for post-game analysis and learning
- **Seed-based board generation** — share and reproduce specific board configurations via a seed string
- **Full keyboard navigation** — arrow keys and keyboard shortcuts for accessibility compliance
- **Sound effects** — optional audio feedback for cell reveals, flag placement, and game-end events
- **Localisation (i18n)** — multi-language support using Python's `gettext` module
- **Web-based interface** — port the decoupled game logic to a browser frontend via Flask or PyScript

---

## Version Control

This project uses **Git** for version control, with the remote repository hosted on **GitHub**.
Commit messages follow the [Conventional Commits](https://www.conventionalcommits.org/) specification.

```bash
# View commit history
git log --oneline

# Create a new feature branch
git checkout -b feature/my-feature

# Stage and commit changes
git add .
git commit -m "feat: add descriptive commit message"

# Push branch to remote
git push origin feature/my-feature
```

Common commit prefixes: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for full terms.

---

*Developed as a university software engineering project — Python Application Development.*
