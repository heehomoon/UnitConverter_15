from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from boundary.formatter import format_table
from boundary.parser import FormatError, NegativeValueError


def default_unit_ratios() -> dict[str, float]:
    return {
        "meter": 1.0,
        "feet": 3.28084,
        "yard": 1.09361,
    }


class MainWindow(QMainWindow):
    def __init__(self, unit_ratios: dict[str, float] | None = None) -> None:
        super().__init__()
        self._ratios = unit_ratios if unit_ratios is not None else default_unit_ratios()

        self.setWindowTitle("Unit Converter")
        self.setMinimumWidth(420)

        central = QWidget(self)
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        hint = QLabel('입력 형식: unit:value (예: meter:2.5)', central)
        layout.addWidget(hint)

        self.input_field = QLineEdit(central)
        self.input_field.setObjectName("inputField")
        self.input_field.setPlaceholderText("meter:2.5")
        layout.addWidget(self.input_field)

        self.convert_button = QPushButton("변환", central)
        self.convert_button.setObjectName("convertButton")
        self.convert_button.clicked.connect(self.run_convert)
        layout.addWidget(self.convert_button)

        self.output_view = QTextEdit(central)
        self.output_view.setObjectName("outputView")
        self.output_view.setReadOnly(True)
        layout.addWidget(self.output_view)

        self.input_field.returnPressed.connect(self.run_convert)

    def run_convert(self) -> None:
        raw = self.input_field.text()
        try:
            text = format_table(raw, self._ratios)
        except (FormatError, NegativeValueError) as exc:
            text = str(exc)
        self.output_view.setPlainText(text)
