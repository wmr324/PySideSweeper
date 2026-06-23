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
- **Hidden mine grid** — mines are randomly placed at the start of each new game
- **Cell revealing** — left-click to reveal a cell; safe cells display adjacent mine counts
- **Mine flagging** — right-click to place or remove a flag on a suspected mine
- **Win / Lose detection** — the game correctly evaluates and announces both end conditions
- **New game / restart** — start a fresh game at any time without restarting the application
- **Difficulty levels** — Easy, Medium, and Hard configurations with distinct grid sizes
- **Board shapes** — Rectangle, Circle, Cross, and Custom (user-drawn) grid shapes
- **Input validation & error handling** — all interactions and internal state transitions are validated

---

## Project Structure

The project follows a **modular architecture** that separates responsibilities into four distinct
layers: UI, game logic, utilities, and tests. No layer depends on layers above it.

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
│   │                              #   reveal rules, win/lose detection
│   ├── gui.py                     # MainWindow: Qt6 window, grid rendering,
│   │                              #   dialogs, status bar
│   └── controller.py              # MinesweeperController: wires engine ↔ GUI,
│                                  #   handles all user-interaction callbacks
│
├── utils/                         # Utility / helper layer
│   ├── __init__.py
│   ├── timer.py                   # Game timer logic
│   ├── validator.py               # Input validation helpers
│   └── constants.py               # Global constants (colours, sizes, defaults)
│
├── tests/                         # Unit test suite
│   ├── __init__.py
│   ├── test_core_logic.py         # Tests for board initialisation and mine placement
│   ├── test_controller.py         # Tests for controller callbacks and state transitions
│   └── test_validator.py          # Tests for input validation utilities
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
│  buttons · dialogs · status bar          │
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
│     Utility / Helper Layer  (utils/)     │
│  Timer · constants · validators          │
└──────────────────────────────────────────┘
```

### Design Principles Applied

| Principle | Application |
|-----------|-------------|
| **SRP** — Single Responsibility | Each class has one clearly defined responsibility. `MinesweeperEngine` manages board state and rules; `MinesweeperController` handles event routing; `MainWindow` handles rendering only. |
| **OCP** — Open / Closed | Difficulty levels and board shapes are defined as data objects. New variants can be added without modifying existing logic. |
| **LSP** — Liskov Substitution | UI components subclass Qt6 base widgets without altering their expected behaviour or contract. |
| **ISP** — Interface Segregation | The GUI and logic layers communicate through narrow, purpose-specific method calls rather than wide interfaces. |
| **DIP** — Dependency Inversion | The controller depends on engine abstractions rather than concrete board implementations. |
| **DRY** — Don't Repeat Yourself | Shared constants, colour definitions, and validation logic are centralised in `utils/`. |
| **POLA** — Principle of Least Astonishment | Public methods do exactly what their names imply; no hidden side effects or unexpected state mutations. |

---

## Technologies Used

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.10+ | Core programming language |
| **PySide6** | 6.11.1 | Qt6 GUI framework — windows, widgets, dialogs, event loop |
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

This installs PySide6 and all other required packages automatically.

---

## Running the Application

```bash
python main.py
```

On launch, two dialogs appear in sequence asking you to select a **difficulty level** and a
**board shape**. The game window opens immediately after confirming both choices.

### Startup Dialogs

| Dialog | Options |
|--------|---------|
| Difficulty | Łatwy (Easy) · Średni (Medium) · Trudny (Hard) |
| Board shape | Prostokąt · Koło · Krzyż · Własny kształt |

### In-game Controls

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
pytest --cov=app --cov=utils --cov-report=term-missing
```

### Generate an HTML coverage report

```bash
pytest --cov=app --cov=utils --cov-report=html
# Open htmlcov/index.html in a browser
```

### Coverage targets

| Module | Target |
|--------|--------|
| `app/core_logic.py` | ≥ 90 % |
| `app/controller.py` | ≥ 85 % |
| `utils/validator.py` | ≥ 95 % |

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

- **Custom board configuration** — allow users to specify arbitrary grid dimensions and mine counts
- **Persistent high-score leaderboard** — record and display best completion times per difficulty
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
