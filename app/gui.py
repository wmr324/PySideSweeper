# app/gui.py
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QVBoxLayout, QPushButton
from PySide6.QtCore import QSize

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Saper z Edytorem Poziomów 2026")
        self.setMinimumSize(500, 500)
        
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        self.main_layout = QVBoxLayout(self.main_widget)
        
        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        self.grid_layout.setSpacing(2)
        self.main_layout.addWidget(self.grid_widget)

        self.save_button = QPushButton("Zatwierdź kształt i START")
        self.save_button.setFixedHeight(40)
        self.save_button.hide() 
        self.main_layout.addWidget(self.save_button)

        self.buttons = {}

    def create_grid(self, rows, cols):
        for r in range(rows):
            for c in range(cols):
                btn = QPushButton()
                btn.setFixedSize(QSize(40, 40))
                self.grid_layout.addWidget(btn, r, c)
                
                btn.clicked.connect(lambda checked=False, row=r, col=c: self.on_cell_clicked(row, col))
                
                self.buttons[(r, c)] = btn

    def on_cell_clicked(self, r, c):
        print(f"Kliknięto pole: wiersz {r}, kolumna {c}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())