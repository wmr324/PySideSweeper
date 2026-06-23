if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication, QInputDialog
    from app.core_logic import MinesweeperEngine
    from app.gui import MainWindow
    from app.controller import MinesweeperController

    app = QApplication(sys.argv)
    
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