if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication
    from app.core_logic import MinesweeperEngine
    from app.gui import MainWindow
    from app.controller import MinesweeperController

    app = QApplication(sys.argv)
    
    game_logic = MinesweeperEngine(rows=10, cols=10, mines_count=12)
    
    gui_window = MainWindow()
    
    controller = MinesweeperController(game_logic, gui_window)
    
    gui_window.show()
    sys.exit(app.exec())