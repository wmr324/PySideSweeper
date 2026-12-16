# app/gui.py
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QVBoxLayout, QPushButton, QSizePolicy
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QFont

class MainWindow(QMainWindow):
    def __init__(self, rows, cols):
        super().__init__()
        self.setWindowTitle("PySweeper")
        self.setMinimumSize(24 * cols, 24 * rows)
        self.resize(24 * cols, 24 * rows)

        self.menu_bar = self.menuBar()

        self.game_menu = self.menu_bar.addMenu("Gra")

        self.diff_menu = self.game_menu.addMenu("Poziom trudności")
        self.act_easy = self.diff_menu.addAction("Łatwy (10x10)")
        self.act_medium = self.diff_menu.addAction("Średni (14x14)")
        self.act_hard = self.diff_menu.addAction("Trudny (18x18)")
        self.act_custom = self.diff_menu.addAction("Własny...")

        self.shape_menu = self.game_menu.addMenu("Kształt planszy")
        self.act_shape_default = self.shape_menu.addAction("Klasyczny (Kwadrat)")
        self.act_shape_circle = self.shape_menu.addAction("Koło")
        self.act_shape_cross = self.shape_menu.addAction("Krzyż")
        self.act_shape_custom = self.shape_menu.addAction("Własny kształt (Edytor)...")

        self.game_menu.addSeparator()

        self.act_scores = self.game_menu.addAction("🏆 Hall of Fame (Wyniki)")
        self.act_restart = self.game_menu.addAction("Restartuj Grę")
        self.act_exit = self.game_menu.addAction("Zakończ")
        
        self.act_exit.triggered.connect(self.close)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        
        self.grid_layout = QGridLayout()
        self.grid_layout.setSpacing(1)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.grid_contatiner = QWidget()
        self.grid_contatiner.setLayout(self.grid_layout)
        self.main_layout.addWidget(self.grid_contatiner, 0, Qt.AlignmentFlag.AlignCenter)
        
        self.buttons = {}
        self.init_grid(rows, cols)

        self.save_button = QPushButton("Zatwierdź kształt i rozpocznij grę")
        self.main_layout.addWidget(self.save_button)
        self.save_button.hide()

    def init_grid(self, rows, cols):
        while self.grid_layout.count():
            child = self.grid_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        self.buttons = {}
        for r in range(rows):
            for c in range(cols):
                btn = QPushButton("")
                btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                self.grid_layout.addWidget(btn, r, c)
                self.buttons[(r, c)] = btn

        for r in range(rows):
            self.grid_layout.setRowStretch(r, 0)
        for c in range(cols):
            self.grid_layout.setColumnStretch(c, 0)

        self.grid_layout.setSizeConstraint(QGridLayout.SizeConstraint.SetMinAndMaxSize)
        self.setMinimumSize(30 * cols, 30 * rows)
        self.adjustSize()
        self.resize_grid()
        
    def create_grid(self, rows, cols):
        for r in range(rows):
            for c in range(cols):
                btn = QPushButton()
                btn.setFixedSize(QSize(40, 40))
                btn.setFont(32)
                self.grid_layout.addWidget(btn, r, c)
                
                btn.clicked.connect(lambda checked=False, row=r, col=c: self.on_cell_clicked(row, col))
                
                self.buttons[(r, c)] = btn

    def on_cell_clicked(self, r, c):
        print(f"Kliknięto pole: wiersz {r}, kolumna {c}")


    def resizeEvent(self, event):
        """Skaluje kafelki do maksymalnego możliwego kwadratu mieszczącego się w oknie"""
        super().resizeEvent(event)
        
        if not self.buttons:
            return

        self.resize_grid()
            
    
    def resize_grid(self):
        rows = max(r for r, c in self.buttons.keys()) + 1
        cols = max(c for r, c in self.buttons.keys()) + 1
                
        available_w = self.centralWidget().width() - 40
        available_h = self.centralWidget().height() - 40
        if hasattr(self, 'save_button') and self.save_button.isVisible():
            available_h -= self.save_button.height() + 10
                    
        tile_size = min(available_w // cols, available_h // rows)
        tile_size = max(18, tile_size)
                
        for btn in self.buttons.values():
            btn.setFixedSize(tile_size, tile_size)
            


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())