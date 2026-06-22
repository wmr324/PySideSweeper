# app/controller.py
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMessageBox
from app.core_logic import MinesweeperEngine
from app.gui import MainWindow

class MinesweeperController:
    def __init__(self, logic: MinesweeperEngine, gui: MainWindow):
        self.logic = logic
        self.gui = gui
        
        self.connect_signals()

    def connect_signals(self):
        for (r, c), btn in self.gui.buttons.items():
            btn.clicked.connect(lambda checked=False, r_val=r, c_val=c: self.handle_left_click(r_val, c_val))

            btn.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
            btn.customContextMenuRequested.connect(lambda pos, r_val=r, c_val=c: self.handle_right_click(r_val, c_val))

    def handle_left_click(self, r: int, c: int):
        if self.logic.game_over or self.logic.won:
            return

        alive = self.logic.reveal_cell(r, c)

        self.update_gui_board()

        if not alive:
            self.gui.setWindowTitle("Saper - PRZEGRANA! (Bomba!)")
            self.show_popup("Koniec gry!", "Trafiłeś na minę. Przegrałeś!", QMessageBox.Icon.Critical)
            self.reveal_all_mines()
        elif self.logic.won:
            self.gui.setWindowTitle("Saper - WYGRANA! Gratulacje!")
            self.show_popup("Zwycięstwo!", "Oczyściłeś całą planszę. Wygrałeś!", QMessageBox.Icon.Information)

    def handle_right_click(self, r: int, c: int):
        if self.logic.game_over or self.logic.won:
            return

        self.logic.toggle_flag(r, c)

        self.update_gui_board()

    def update_gui_board(self):
        for r in range(self.logic.rows):
            for c in range(self.logic.cols):
                cell_state = self.logic.state[r][c] # 'hidden', 'revealed', 'flagged'
                btn = self.gui.buttons[(r, c)]

                if cell_state == 'disabled':
                    btn.setEnabled(False)
                    btn.setText("")
                    btn.setStyleSheet("background-color: transparent; border: none;")

                elif cell_state == 'revealed':
                    btn.setEnabled(False)
                    val = self.logic.board[r][c]
                    if val == -1:
                        btn.setText("💣")
                        btn.setStyleSheet("background-color: red;")
                    elif val > 0:
                        btn.setText(str(val))
                        btn.setStyleSheet("background-color: lightgray; font-weight: bold;")
                    else:
                        btn.setText("")
                        btn.setStyleSheet("background-color: lightgray;")
                
                elif cell_state == 'flagged':
                    btn.setText("🚩")
                    btn.setStyleSheet("color: red; font-weight: bold;")
                
                elif cell_state == 'hidden':
                    btn.setEnabled(True)
                    btn.setText("")
                    btn.setStyleSheet("")

    def reveal_all_mines(self):
        """Pomocnicza funkcja pokazująca wszystkie bomby po przegranej"""
        for r in range(self.logic.rows):
            for c in range(self.logic.cols):
                if self.logic.board[r][c] == -1:
                    self.gui.buttons[(r, c)].setText("💣")

    def show_popup(self, title: str, message: str, icon: QMessageBox.Icon):
        msg_box = QMessageBox(self.gui)
        msg_box.setIcon(icon)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()