# Saper JS 2026 (Minesweeper with Board Shape Editor)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-PySide6%20%28Qt6%29-41CD52?logo=qt&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-pytest-orange?logo=pytest)
![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Validation](https://img.shields.io/badge/Validation-Pydantic-E92063?logo=pydantic&logoColor=white)
![Packaging](https://img.shields.io/badge/Packaging-PyInstaller-purple)

A modern, highly customizable desktop clone of the classic **Minesweeper** game built in Python using **PySide6 (Qt for Python)**. Apart from classic difficulty levels, this project features pre-defined board shapes (Circle, Cross) and an interactive **Board Shape Editor** that allows users to design custom layouts by excluding specific tiles from the game logic. 

The application strictly follows software engineering best practices, emphasizing clean architecture (**MVC pattern**), robust input validation (**Pydantic**), local data persistence (**SQLite**), automated testing (**pytest**), and deployment preparation (**PyInstaller**).

---

## 🚀 Features

- **Classic Gameplay & Modern Controls**: Left-click to reveal cells, right-click to place/remove flags, and automatic chord clearing for cells with completed neighboring flags.
- **Dynamic Board Shapes**: Play on non-rectangular boards including pre-configured **Circle** and **Cross** masks.
- **Interactive Shape Editor**: Customize your own board before a match begins. Toggle tiles on/off to create unique maps; disabled tiles are excluded from mine placement and rendering logic.
- **Persistent Leaderboard**: Keeps track of your best completion times. Player names are locally saved to an **SQLite database** upon winning.
- **Data Validation**: Player names and match metadata are strictly validated using **Pydantic schemas** to ensure data integrity, restrict name lengths (2-15 alphanumeric characters), and prevent unexpected persistence anomalies.
- **Dynamic Window Resizing**: High-performance layout recalculation that automatically tightens cell proportions to maintain a perfect 1:1 aspect ratio, preventing tile stretching when maximizing or resizing the window.

---

## 🛠️ Architecture & Design Principles

The codebase is built around the **Model-View-Controller (MVC)** architectural pattern to separate the graphical presentation layer from core business rules and data models.

### 1. Separation of Layers
- **Model (`app/core_logic.py`)**: A pure Python implementation of the Minesweeper engine. It remains completely decoupled from the GUI framework (does not import PySide6). It manages the grid dictionary, mine placements, cell state transitions, flood-fill reveal algorithms, and win/loss evaluations.
- **View (`app/gui.py`)**: Responsible entirely for UI construction, visual layouts, themes, stylesheets, window centering wrappers, and custom event propagation (like context menus for right-clicks).
- **Controller (`app/controller.py`)**: Acts as the operational bridge. It binds user interactions from the View to state modifications in the Model, handles game resets, triggers leaderboard database saves, handles schema validation errors, and updates the view reactively.

### 2. Design Principles Applied
- **SOLID**: High cohesion and low coupling. For instance, the database layer handles strictly SQL storage operations, while the logic engine focuses on game state.
- **DRY (Don't Repeat Yourself)**: Tile sizing, grid rendering updates, and state calculations are centralized into unified, reusable routines.
- **POLA (Principle of Least Astonishment)**: The UI mimics predictable system workflows; menu options react immediately, window resizing dynamically clamps layout boundaries safely, and form validations provide clear graphical popups (`QMessageBox`) upon errors.

---

## 📂 Project Structure

```text
Projekt_Jezyki_Skryptowe/
│
├── main.py                 # Application entry point
├── Saper2026.spec          # PyInstaller deployment configuration script
├── requirements.txt        # Managed third-party dependencies
│
├── app/                    # Main application package
│   ├── __init__.py
│   ├── controller.py       # MVC Controller - links UI events with core engine
│   ├── core_logic.py       # MVC Model - pure Python game logic & rules
│   ├── gui.py              # MVC View - PySide6 window layouts & custom widgets
│   ├── database.py         # Data Access Object (DAO) for local SQLite storage
│   └── schemas.py          # Pydantic data validation contracts
│
└── tests/                  # Automated test suite
    ├── __init__.py
    └── test_logic.py       # pytest specifications covering core engine & boundaries
```

---

## ⚙️ Requirements & Installation

Ensure you have **Python 3.10+** installed on your machine.

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/your-username/Projekt_Jezyki_Skryptowe.git](https://github.com/your-username/Projekt_Jezyki_Skryptowe.git)
   cd Projekt_Jezyki_Skryptowe
   ```

2. **Create and activate a virtual environment** (highly recommended):
   ```bash
   python -m venv .venv
   # On Linux/macOS:
   source .venv/bin/activate
   # On Windows:
   .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🎮 Running the Application

To launch the desktop application, run the main script from your virtual environment terminal:
```bash
python main.py
```

### How to configure the board:
- The game launches in standard **Beginner** mode with a classic rectangular layout.
- Use the top menu bar (**Gra -> Poziom trudności...** or **Gra -> Kształt planszy...**) to dynamically shift configuration.
- To use a custom layout, navigate to **Gra -> Kształt planszy -> Edytor kształtu (Edytor)...**. Click cells to draw/exclude them from the board, then click the **Zapisz i Graj** button appearing below the board to initialize your custom match.
- High scores can be viewed anytime by selecting **Gra -> Tabela Wyników**.

---

## 🧪 Running Tests

Core algorithms—such as flood-fill tile revealing, cell mapping math for special masks (Circle, Cross), neighbor mine counts, and game states—are rigorously validated.

Execute the automated test runner via `pytest`:
```bash
pytest
```

---

## 📦 Deployment & Packaging

To compile the entire modular Python application into a standalone native executable file (`.exe` on Windows, binary on Linux/macOS) that can run without Python installed, use **PyInstaller**:

```bash
pyinstaller --onefile Saper2026.spec
```

The self-contained binary will be generated inside the newly created **`dist/`** directory, while intermediate compiler logs are isolated in `build/`.

---

## 🔮 Future Improvements

- **Global High-Score API**: Migrate local SQLite high-score storage to a centralized cloud back-end.
- **Custom Themes**: Add full retro Windows 95 skin asset capabilities or native dark modes via modern QSS files.
- **Sound Effects**: Implement audio triggers using PySide6 multimedia components for mine explosions, flag pinning, and victory conditions.
- **Animations**: Introduce graphical ripple effects and animations during flood-fill cells revealing.