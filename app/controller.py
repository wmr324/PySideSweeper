# app/controller.py
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMessageBox, QInputDialog, QDialog
from app.database import ScoreboardDatabase, GameResultSchema
from app.core_logic import MinesweeperEngine
from app.gui import MainWindow
from app.config_manager import ConfigManager
from app.custom_size_dialog import CustomSizeDialog
from pydantic import ValidationError

class MinesweeperController:
    def __init__(self, logic: MinesweeperEngine, gui: MainWindow):
        self.logic = logic
        self.gui = gui
        self.db = ScoreboardDatabase()

        self.is_editor_mode = False

        self.connect_board_events()

        self.gui.act_easy.triggered.connect(lambda: self.change_game_config("easy", self.logic.shape))
        self.gui.act_medium.triggered.connect(lambda: self.change_game_config("medium", self.logic.shape))
        self.gui.act_hard.triggered.connect(lambda: self.change_game_config("hard", self.logic.shape))
        self.gui.act_custom.triggered.connect(self.open_custom_size_window)
        
        self.gui.act_shape_default.triggered.connect(lambda: self.change_game_config(None, "default"))
        self.gui.act_shape_circle.triggered.connect(lambda: self.change_game_config(None, "circle"))
        self.gui.act_shape_cross.triggered.connect(lambda: self.change_game_config(None, "cross")) 
        self.gui.act_shape_custom.triggered.connect(self.handle_custom_shape_menu)
        
        self.gui.act_scores.triggered.connect(self.show_scoreboard)
        self.gui.act_restart.triggered.connect(lambda: self.change_game_config(None, self.logic.shape))

    def change_game_config(self, difficulty, shape):
        from app.core_logic import MinesweeperEngine
        self.is_editor_mode = False

        current_diff = difficulty if difficulty else (self.logic.difficulty if hasattr(self.logic, 'difficulty') else "easy")

        self.logic = MinesweeperEngine(difficulty=current_diff, shape=shape)

        self.gui.init_grid(self.logic.rows, self.logic.cols)     
        self.connect_board_events()
        self.update_gui_board()

    def connect_board_events(self):
        for (r, c), btn in self.gui.buttons.items():
            btn.clicked.connect(lambda checked=False, r_val=r, c_val=c: self.handle_left_click(r_val, c_val))
            btn.setContextMenuPolicy(Qt.CustomContextMenu)
            btn.customContextMenuRequested.connect(lambda pos, r_val=r, c_val=c: self.handle_right_click(r_val, c_val))

    def connect_signals(self):
        for (r, c), btn in self.gui.buttons.items():
            btn.clicked.connect(lambda checked=False, r_val=r, c_val=c: self.handle_left_click(r_val, c_val))

            btn.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
            btn.customContextMenuRequested.connect(lambda pos, r_val=r, c_val=c: self.handle_right_click(r_val, c_val))

    def handle_custom_shape_menu(self):
        self.change_game_config(self.logic.difficulty, "custom")

        self.is_editor_mode = True
        self.gui.setWindowTitle("Saper - TRYB EDYTORA (Klikaj kafelki, aby zablokować pola)")

        if hasattr(self.gui, 'save_button'):
            self.gui.save_button.show()
            try: self.gui.save_button.clicked.disconnect()
            except RuntimeError: pass
            self.gui.save_button.clicked.connect(self.start_game_from_editor)
        else:
            self.show_popup("Tryb Edytora", "Zaprojektuj planszę. Ponieważ nie dodano jeszcze przycisku zapisu w GUI, gra uruchomi się automatycznie po kliknięciu w menu 'Restartuj Grę'.", QMessageBox.Icon.Information)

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

    def open_custom_size_window(self):
        # Pobieramy obecne ustawienia z config.json
        config = ConfigManager.load_config()
        
        dialog = CustomSizeDialog(
            self.gui, 
            current_w=config.get("width", 10), 
            current_h=config.get("height", 10), 
            current_mines=config.get("mines", 10)
        )
        
        if dialog.exec() == QDialog.Accepted:
            width, height, mines = dialog.get_values()
            
            # 1. Zapisujemy nowe wymiary w config.json
            config["width"] = width
            config["height"] = height
            config["mines"] = mines
            ConfigManager.save_config(config)

            # 2. Restartujemy grę w trybie custom z wybranym kształtem
            self.change_game_config("custom", self.logic.shape)

    def start_game_from_editor(self):
        self.is_editor_mode = False
        if hasattr(self.gui, 'save_button'):
            self.gui.save_button.hide()
        self.gui.setWindowTitle("Saper 2026 - Gra rozpoczęta!")

        self.logic.confirm_custom_shape_and_start(self.logic.board)
        self.update_gui_board()

    def update_gui_board(self):
        for r in range(self.logic.rows):
            for c in range(self.logic.cols):
                cell_state = self.logic.state[r][c] # 'hidden', 'revealed', 'flagged'
                btn = self.gui.buttons[(r, c)]

                if cell_state == 'disabled' or self.logic.board[r][c] == -2:
                    btn.setEnabled(False)
                    btn.setText("")
                    btn.setStyleSheet("background-color: #1e1e1e; border: none;")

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
            
        box = QMessageBox(self.gui)
        box.setWindowTitle("Saper 2026 - Hall of Fame")
        box.setText(text)
        box.setStyleSheet("font-family: monospace;")
        box.exec()