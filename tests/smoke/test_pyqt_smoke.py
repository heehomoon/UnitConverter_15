import pytest

from boundary.gui.main_window import MainWindow


@pytest.mark.smoke
def test_smoke_window_launches(qtbot):
    window = MainWindow()
    qtbot.addWidget(window)

    assert window.windowTitle() == "Unit Converter"
    assert window.input_field.objectName() == "inputField"
    assert window.convert_button.objectName() == "convertButton"
    assert window.output_view.objectName() == "outputView"


@pytest.mark.smoke
def test_smoke_convert_meter_shows_table(qtbot, unit_ratios):
    window = MainWindow(unit_ratios=unit_ratios)
    qtbot.addWidget(window)

    window.input_field.setText("meter:2.5")
    window.run_convert()

    output = window.output_view.toPlainText()
    lines = [line for line in output.splitlines() if line.strip()]
    assert len(lines) >= 3
    assert "feet" in output
    assert "yard" in output


@pytest.mark.smoke
def test_smoke_format_error_shown(qtbot, unit_ratios):
    window = MainWindow(unit_ratios=unit_ratios)
    qtbot.addWidget(window)

    window.input_field.setText("meter")
    window.run_convert()

    assert window.output_view.toPlainText() == "형식 오류"
