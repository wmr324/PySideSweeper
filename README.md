# 💣 Minesweeper — Python GUI Application

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-PySide6%20%28Qt6%29-41CD52?logo=qt&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-pytest-orange?logo=pytest)
![Coverage](https://img.shields.io/badge/Coverage-≥90%25-brightgreen)
![Packaging](https://img.shields.io/badge/Packaging-PyInstaller-purple)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

> A classic Minesweeper game implemented in Python with a graphical user interface built on
> **PySide6 (Qt6)**, following modern software engineering principles — SOLID, DRY, and POLA —
> with strict separation of concerns across all application layers.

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

The application is written entirely in **Python** and uses **PySide6** — the official Python
binding for the Qt6 framework — for its graphical user interface. The game logic layer is
completely decoupled from the presentation layer, making each module independently testable and
easy to extend.

---

## Features

- **Classic Minesweeper gameplay** — faithful recreation of the original rules and mechanics
- **Hidden mine grid** — mines are randomly placed on the first click of each new game, guaranteeing a safe first move
- **Cell revealing** — left-click to reveal a cell; safe cells display adjacent mine counts
- **Mine flagging** — right-click to place or remove a flag on a suspected mine
- **Win / Lose detection** — the game correctly evaluates and announces both end conditions
- **New game / restart** — start a fresh game at any time without restarting the application
- **Difficulty levels** — Easy (10×10, 12 mines), Medium (14×14, 30 mines), and Hard (18×18, 60 mines)
- **Board shapes** — Classic (square), Circle, Cross, and Custom (user-drawn editor mode)
- **Custom shape editor** — block individual cells to define a custom board layout before the game starts
- **Persistent scoreboard** — completion times are saved to a local SQLite database and displayed in a Hall of Fame
- **Input validation** — player names are validated (2–15 alphanumeric characters) using Pydantic before saving

---

## Project Structure

The project follows a **modular architecture** that separates responsibilities into distinct
layers: UI, game logic, data persistence, and tests. No layer depends on layers above it.

```
minesweeper/
│
├── main.py                        # Application entry point
├── README.md                      # Project documentation
├── requirements.txt               # Project dependencies
│
├── app/                           # Core application package
│   ├── __init__.py
│   ├── core_logic.py              # MinesweeperEngine: board state, mine placement,
│   │                              #   reveal rules, shape masks, win/lose detection
│   ├── gui.py                     # MainWindow: Qt6 window, grid rendering,
│   │                              #   menu bar, dialogs, tile scaling
│   ├── controller.py              # MinesweeperController: wires engine ↔ GUI,
│   │                              #   handles all user-interaction callbacks
│   └── database.py                # ScoreboardDatabase: SQLite persistence;
│                                  #   GameResultSchema: Pydantic validation model
│
├── tests/                         # Unit test suite
│   ├── __init__.py
│   └── test_core_logic.py         # Tests for MinesweeperEngine (board init,
│                                  #   mine placement, reveal, flags, shapes, win/lose)
│
└── assets/                        # Static resources
    ├── icon.ico                   # Application window icon
    └── images/                    # Image assets (flags, mines, digits)
```

---

## Architecture

The application is built on a **three-layer modular architecture** that enforces a strict separation
of concerns, in line with the Single Responsibility Principle from SOLID.

```
┌──────────────────────────────────────────┐
│          UI Layer  (app/gui.py)          │
│  Qt6 MainWindow · grid rendering         │
│  menu bar · dialogs · tile scaling       │
└───────────────────┬──────────────────────┘
                    │  calls
┌───────────────────▼──────────────────────┐
│    Controller Layer  (app/controller.py) │
│  Wires GUI events to game logic          │
│  Translates user actions → engine calls  │
└───────────────────┬──────────────────────┘
                    │  drives
┌───────────────────▼──────────────────────┐
│   Game Logic Layer  (app/core_logic.py)  │
│  Board state · mine placement            │
│  reveal rules · win/lose detection       │
└───────────────────┬──────────────────────┘
                    │  uses
┌───────────────────▼──────────────────────┐
│   Persistence Layer  (app/database.py)   │
│  SQLite scores · Pydantic validation     │
└──────────────────────────────────────────┘
```

### Design Principles Applied

| Principle | Application |
|-----------|-------------|
| **SRP** — Single Responsibility | Each class has one clearly defined responsibility. `MinesweeperEngine` manages board state and rules; `MinesweeperController` handles event routing; `MainWindow` handles rendering only; `ScoreboardDatabase` handles persistence. |
| **OCP** — Open / Closed | Difficulty levels and board shapes are defined as data objects. New variants can be added without modifying existing logic. |
| **LSP** — Liskov Substitution | UI components subclass Qt6 base widgets without altering their expected behaviour or contract. |
| **ISP** — Interface Segregation | The GUI and logic layers communicate through narrow, purpose-specific method calls rather than wide interfaces. |
| **DIP** — Dependency Inversion | The controller depends on engine abstractions rather than concrete board implementations. |
| **DRY** — Don't Repeat Yourself | Shared configuration (difficulty settings, board dimensions) is centralised in `core_logic.py`. |
| **POLA** — Principle of Least Astonishment | Public methods do exactly what their names imply; no hidden side effects or unexpected state mutations. |

---

## Technologies Used

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.10+ | Core programming language |
| **PySide6** | 6.11.1 | Qt6 GUI framework — windows, widgets, dialogs, event loop |
| **pydantic** | — | Player name validation via `GameResultSchema` |
| **sqlite3** | stdlib | Persistent scoreboard storage (built-in, no extra install) |
| **pytest** | 8.3.5 | Unit testing framework |
| **pytest-cov** | 5.0.0 | Test coverage measurement and reporting |
| **pytest-mock** | 3.14.0 | Mocking utilities for isolated unit tests |
| **pylint** | 3.3.2 | Static code analysis and quality enforcement |
| **black** | 24.10.0 | Automatic code formatter (PEP 8 compliant) |
| **isort** | 5.13.2 | Automatic import sorting |
| **pycodestyle** | 2.11.1 | PEP 8 style compliance checker |
| **PyInstaller** | 6.11.1 | Packaging into a standalone distributable executable |
| **Git / GitHub** | — | Version control and remote source code hosting |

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

This installs PySide6, Pydantic, and all other required packages automatically.

---

## Running the Application

```bash
python main.py
```

The game window opens immediately. Use the **menu bar** to configure the game before or during play.

### In-game Controls

| Action | Input |
|--------|-------|
| Reveal a cell | Left-click |
| Place / remove a flag | Right-click |
| Change difficulty | Menu → Game → Difficulty level |
| Change board shape | Menu → Game → Board shape |
| Open custom shape editor | Menu → Game → Board shape → Custom shape (Editor)... |
| View Hall of Fame | Menu → Game → 🏆 Hall of Fame |
| Restart game | Menu → Game → Restart Game |
| Quit | Menu → Game → Exit |

### Board Shapes

| Shape | Description |
|-------|-------------|
| Classic (Square) | Standard rectangular grid |
| Circle | Elliptical mask applied to the grid |
| Cross | Cross-shaped active area |
| Custom (Editor) | Click tiles to disable them, then confirm to start |

---

## Testing

The project includes a unit test suite that covers all key functions of the game logic layer.
Tests are written with **pytest** and located in `tests/test_core_logic.py`.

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
pytest --cov=app --cov-report=term-missing
```

### Generate an HTML coverage report

```bash
pytest --cov=app --cov-report=html
# Open htmlcov/index.html in a browser
```

### Coverage targets

| Module | Target |
|--------|--------|
| `app/core_logic.py` | ≥ 90 % |
| `app/controller.py` | ≥ 85 % |
| `app/database.py` | ≥ 80 % |

---

## Deployment & Packaging

**PyInstaller** is used to package the application into a single standalone executable that can be
distributed and run on a target machine without a Python or PySide6 installation.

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

> **Note:** PySide6 bundles Qt6 shared libraries automatically. The resulting executable is
> larger than a Tkinter build but requires no additional runtime on the target machine.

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

- **Cascade reveal animation** — smooth animated flood-fill using Qt6 animation framework
- **Theme support** — switchable dark and light colour schemes via Qt6 stylesheets (QSS)
- **Replay and undo** — step backward through moves for post-game analysis and learning
- **Seed-based board generation** — share and reproduce specific board configurations via a seed string
- **Full keyboard navigation** — arrow keys and keyboard shortcuts for accessibility compliance
- **Sound effects** — optional audio feedback using Qt6 `QSoundEffect` or `QMediaPlayer`
- **Localisation (i18n)** — multi-language support using Qt6's `QTranslator` mechanism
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
