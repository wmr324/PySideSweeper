from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, 
    QSpinBox, QDialogButtonBox, QMessageBox
)

class CustomSizeDialog(QDialog):
    def __init__(self, parent=None, current_w=10, current_h=10, current_mines=10):
        super().__init__(parent)
        self.setWindowTitle("Własny rozmiar planszy")
        self.resize(260, 160)

        layout = QVBoxLayout(self)
        form_layout = QFormLayout()

        # Pola wyboru liczb (QSpinBox)
        self.width_input = QSpinBox()
        self.width_input.setRange(8, 50)
        self.width_input.setValue(current_w)

        self.height_input = QSpinBox()
        self.height_input.setRange(8, 30)
        self.height_input.setValue(current_h)

        self.mines_input = QSpinBox()
        self.mines_input.setRange(1, 500)
        self.mines_input.setValue(current_mines)

        form_layout.addRow("Szerokość (8-50):", self.width_input)
        form_layout.addRow("Wysokość (8-30):", self.height_input)
        form_layout.addRow("Liczba min:", self.mines_input)

        layout.addLayout(form_layout)

        # Przyciski OK / Anuluj
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.validate_and_accept)
        self.button_box.rejected.connect(self.reject)
        layout.addWidget(self.button_box)

    def validate_and_accept(self):
        w = self.width_input.value()
        h = self.height_input.value()
        mines = self.mines_input.value()

        # Rezerwujemy miejsce na pierwszy bezpieczny ruch
        max_allowed_mines = (w * h) - 9

        if mines > max_allowed_mines:
            QMessageBox.warning(
                self, 
                "Za dużo min!", 
                f"Dla planszy {w}x{h} maksymalna liczba min to {max_allowed_mines}."
            )
            return

        self.accept()

    def get_values(self) -> tuple[int, int, int]:
        return (
            self.width_input.value(), 
            self.height_input.value(), 
            self.mines_input.value()
        )