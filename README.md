# 💣 Minesweeper — Python GUI Application

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python\&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Tests](https://img.shields.io/badge/Tests-pytest-orange?logo=pytest)
![Packaging](https://img.shields.io/badge/Packaging-PyInstaller-purple)

> A classic Minesweeper game implemented in Python with a graphical user interface, built following modern software engineering principles — SOLID, DRY, and POLA — with strict separation of concerns across all application layers.

---

# Table of Contents

* [Overview](#overview)
* [Features](#features)
* [Project Structure](#project-structure)
* [Architecture](#architecture)
* [Technologies Used](#technologies-used)
* [Installation](#installation)
* [Running the Application](#running-the-application)
* [Testing](#testing)
* [Deployment & Packaging](#deployment--packaging)
* [Future Improvements](#future-improvements)
* [Version Control](#version-control)

---

# Overview

This project is a fully functional implementation of the classic Minesweeper game, developed as a university software engineering assignment.

The primary objective of the project is to produce a maintainable and well-structured codebase that demonstrates professional software development practices, including:

* modular architecture,
* separation of concerns,
* unit testing,
* robust error handling,
* deployment preparation,
* clean and readable code.

The application is written entirely in Python and uses the built-in Tkinter library for the graphical user interface. The game logic layer is completely separated from the presentation layer, making the application easier to maintain, test, and extend.

---

# Features

* Classic Minesweeper gameplay
* Random mine generation
* Interactive graphical user interface
* Cell revealing system
* Mine flagging
* Win and lose condition detection
* Multiple difficulty levels
* Input validation and exception handling
* Modular application architecture
* Unit testing support
* Executable packaging with PyInstaller

---

# Project Structure

```text
minesweeper/
│
├── main.py
├── README.md
├── requirements.txt
│
├── game/
│   ├── __init__.py
│   ├── board.py
│   ├── cell.py
│   ├── game_engine.py
│   └── difficulty.py
│
├── ui/
│   ├── __init__.py
│   ├── app.py
│   ├── board_view.py
│   ├── status_bar.py
│   └── dialogs.py
│
├── utils/
│   ├── __init__.py
│   ├── timer.py
│   ├── validator.py
│   └── constants.py
│
├── tests/
│   ├── __init__.py
│   ├── test_board.py
│   ├── test_cell.py
│   ├── test_game_engine.py
│   └── test_validator.py
│
└── assets/
    ├── icon.ico
    └── images/
```

---

# Architecture

The application follows a modular layered architecture with strict separation between the graphical interface and the game logic.

```text
┌─────────────────────────────────────┐
│             UI Layer                │
│    Tkinter windows and rendering    │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│         Game Logic Layer            │
│   Board state and game mechanics    │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│         Utility Layer               │
│ Validators, constants, timer logic  │
└─────────────────────────────────────┘
```

## Design Principles

| Principle              | Description                                                  |
| ---------------------- | ------------------------------------------------------------ |
| SOLID                  | The project follows object-oriented design principles        |
| DRY                    | Shared logic and constants are reused across the application |
| POLA                   | Functions behave predictably and consistently                |
| Separation of Concerns | UI and game logic are fully separated                        |

---

# Technologies Used

| Technology   | Purpose                    |
| ------------ | -------------------------- |
| Python 3.10+ | Main programming language  |
| Tkinter      | GUI framework              |
| pytest       | Unit testing               |
| pytest-cov   | Test coverage              |
| PyInstaller  | Packaging executable files |
| Git & GitHub | Version control            |

---

# Installation

## Prerequisites

* Python 3.10 or newer
* pip package manager
* Git

## Clone the Repository

```bash
git clone https://github.com/your-username/minesweeper.git
cd minesweeper
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

```bash
python main.py
```

After launching the application, the main game window will appear automatically.

## Controls

| Action            | Input              |
| ----------------- | ------------------ |
| Reveal cell       | Left mouse button  |
| Place/remove flag | Right mouse button |
| Start new game    | Menu option        |
| Change difficulty | Menu option        |

---

# Testing

The project contains unit tests for core game logic and validation modules.

## Run Tests

```bash
pytest
```

## Run Tests with Verbose Output

```bash
pytest -v
```

## Generate Coverage Report

```bash
pytest --cov=game --cov=utils --cov-report=term-missing
```

---

# Deployment & Packaging

The application can be packaged into a standalone executable using PyInstaller.

## Build Executable

```bash
pyinstaller --onefile --windowed --icon=assets/icon.ico --name=Minesweeper main.py
```

The executable file will be generated inside the `dist/` directory.

---

# Future Improvements

Possible future improvements include:

* Custom board sizes
* Save and load functionality
* High-score leaderboard
* Sound effects
* Dark/light themes
* Keyboard controls
* Multiplayer support
* Localization support
* Web-based version

---

# Version Control

The project uses Git for version control and GitHub for repository hosting.

## Example Git Commands

```bash
git init
git add .
git commit -m "Initial commit"
git push origin main
```

---

*Developed as a university project for the “Scripting Languages” course.*
