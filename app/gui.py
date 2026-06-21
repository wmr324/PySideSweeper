# app/gui.py
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QPushButton
from PySide6.QtCore import QSize

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Saper z Edytorem Poziomów 2026")
        self.setMinimumSize(500, 500)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        self.grid_layout = QGridLayout(central_widget)
        self.grid_layout.setSpacing(2)

        self.buttons = {}
        self.create_grid(10, 10)

    def create_grid(self, rows, cols):
        for r in range(rows):
            for c in range(cols):
                btn = QPushButton()
                btn.setFixedSize(QSize(40, 40))
                
                btn.clicked.connect(lambda checked=False, row=r, col=c: self.on_cell_clicked(row, col))
                
                self.grid_layout.addWidget(btn, r, c)
                self.buttons[(r, c)] = btn

    def on_cell_clicked(self, r, c):
        print(f"Kliknięto pole: wiersz {r}, kolumna {c}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())