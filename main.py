if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication, QInputDialog, QMessageBox
    from app.core_logic import MinesweeperEngine
    from app.gui import MainWindow
    from app.controller import MinesweeperController
    from app.database import ScoreboardDatabase

    app = QApplication(sys.argv)

    db = ScoreboardDatabase()

    menu_options = ["Uruchom Grę", "Pokaż Tabelę Wyników"]
    choice, ok_menu = QInputDialog.getItem(None, "Saper 2026", "Co chcesz zrobić?", menu_options, 0, False)
    
    if ok_menu and choice == "Pokaż Tabelę Wyników":
        top_scores = db.get_top_scores(10)
        if not top_scores:
            QMessageBox.information(None, "Wyniki", "Brak zapisanych wyników!")
        else:
            text = "🏆 TOP 10 NAJLEPSZYCH WYNIKÓW 🏆\n\n"
            for idx, (player, diff, shape, duration) in enumerate(top_scores, 1):
                text += f"{idx}. {player} - {diff} ({shape}) - {duration}s\n"
            QMessageBox.information(None, "Saper 2026 - Hall of Fame", text)
        sys.exit(0)
    
    difficulties = ["easy", "medium", "hard"]
    diff, ok1 = QInputDialog.getItem(None, "Saper 2026", "Wybierz poziom trudności:", difficulties, 0, False)
    
    shapes = ["default (prostokąt)", "circle (koło)", "cross (krzyż)", "CUSTOM EDITOR (własny kształt)"]
    shape_choice, ok2 = QInputDialog.getItem(None, "Saper 2026", "Wybierz kształt planszy:", shapes, 0, False)

    shape = "default"
    if "circle" in shape_choice: shape = "circle"
    if "cross" in shape_choice: shape = "cross"
    if "CUSTOM" in shape_choice: shape = "custom"

    if ok1 and ok2:
        game_logic = MinesweeperEngine(difficulty=diff, shape=shape)
        
        gui_window = MainWindow()
        
        gui_window.create_grid(game_logic.rows, game_logic.cols)

        controller = MinesweeperController(game_logic, gui_window)
        controller.update_gui_board()
    
        gui_window.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)