# app/controller.py
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMessageBox, QInputDialog
from app.database import ScoreboardDatabase, GameResultSchema
from app.core_logic import MinesweeperEngine
from app.gui import MainWindow
from pydantic import ValidationError

class MinesweeperController:
    def __init__(self, logic: MinesweeperEngine, gui: MainWindow):
        self.logic = logic
        self.gui = gui
        
        self.is_editor_mode = (self.logic.shape == "custom")

        if self.is_editor_mode:
            self.gui.save_button.show()
            self.gui.save_button.clicked.connect(self.start_game_from_editor)
            self.gui.setWindowTitle("Saper - TRYB EDYTORA (Klikaj, aby wycinać kształt)")

        self.db = ScoreboardDatabase()
        
        self.connect_signals()

    def connect_signals(self):
        for (r, c), btn in self.gui.buttons.items():
            btn.clicked.connect(lambda checked=False, r_val=r, c_val=c: self.handle_left_click(r_val, c_val))

            btn.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
            btn.customContextMenuRequested.connect(lambda pos, r_val=r, c_val=c: self.handle_right_click(r_val, c_val))

    def handle_left_click(self, r: int, c: int):
        if self.is_editor_mode:
            btn = self.gui.buttons[(r, c)]
            if self.logic.board[r][c] == 0:
                self.logic.board[r][c] = -2
                btn.setStyleSheet("background-color: black;")
            else:
                self.logic.board[r][c] = 0
                btn.setStyleSheet("")
            return

        if self.logic.game_over or self.logic.won:
            return

        alive = self.logic.reveal_cell(r, c)

        self.update_gui_board()

        if not alive:
            self.gui.setWindowTitle("Saper - PRZEGRANA! (Bomba!)")
            self.show_popup("Koniec gry!", "Trafiłeś na minę. Przegrałeś!", QMessageBox.Icon.Critical)
            self.reveal_all_mines()
        elif self.logic.won:
            self.update_gui_board()
            self.handle_win_game()

    def handle_right_click(self, r: int, c: int):
        if self.is_editor_mode or self.logic.game_over or self.logic.won:
            return

        self.logic.toggle_flag(r, c)
        self.update_gui_board()

    def handle_win_game(self):
        while True:
            name, ok = QInputDialog.getText(
                self.gui, "Zwycięstwo!", 
                f"Brawo! Twój czas to {self.logic.total_time} sekund.\nWpisz swoje imię (2-15 znaków, alfanumeryczne):"
            )
            if not ok:
                break
            
            try:
                validated_data = GameResultSchema(
                    player_name=name,
                    difficulty=self.logic.difficulty if hasattr(self.logic, 'difficulty') else "easy",
                    shape=self.logic.shape,
                    score_time=max(1, self.logic.total_time)
                )
                
                self.db.save_score(validated_data)
                self.show_popup("Zapisano!", "Twój wynik został dodany do bazy danych!", QMessageBox.Icon.Information)
                self.show_scoreboard()
                break
                
            except ValidationError as e:
                error_msg = e.errors()[0]['msg']
                self.show_popup("Błąd walidacji!", f"Niepoprawne imię: {error_msg}", QMessageBox.Icon.Warning)

    def start_game_from_editor(self):
        self.is_editor_mode = False
        self.gui.save_button.hide()
        self.gui.setWindowTitle("Saper 2026 - Gra rozpoczęta!")

        self.logic.confirm_custom_shape_and_start(self.logic.board)
        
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

    def show_scoreboard(self):
        top_scores = self.db.get_top_scores(limit=10)
        
        if not top_scores:
            self.show_popup("Tabela Wyników", "Brak zapisanych wyników. Bądź pierwszy!", QMessageBox.Icon.Information)
            return
            
        text = "🏆 TOP 10 NAJLEPSZYCH WYNIKÓW 🏆\n\n"
        text += f"{'Miejsce':<8}{'Gracz':<15}{'Poziom':<12}{'Kształt':<15}{'Czas (s)':<10}\n"
        text += "-" * 60 + "\n"
        
        for idx, (player, diff, shape, duration) in enumerate(top_scores, 1):
            text += f"{idx:<8}{player:<15}{diff:<12}{shape:<15}{duration:<10}\n"
            
        QMessageBox.information(self.gui, "Saper 2026 - Hall of Fame", text)