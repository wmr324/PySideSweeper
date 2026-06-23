import sys
from PySide6.QtWidgets import QApplication, QInputDialog, QMessageBox
from app.core_logic import MinesweeperEngine
from app.gui import MainWindow
from app.controller import MinesweeperController
from app.database import ScoreboardDatabase

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    logic = MinesweeperEngine(difficulty="easy", shape="default")
    gui = MainWindow(logic.rows, logic.cols)
    controller = MinesweeperController(logic, gui)
    
    gui.show()
    sys.exit(app.exec())