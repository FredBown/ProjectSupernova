import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Project Supernova")
        self.resize(500, 500)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        layout.setSpacing(20)

        title = QLabel("PROJECT SUPERNOVA")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        status = QLabel("Status: READY")
        status.setAlignment(Qt.AlignCenter)

        start_button = QPushButton("Start Show")
        settings_button = QPushButton("Settings")
        exit_button = QPushButton("Exit")

        start_button.setMinimumHeight(60)
        settings_button.setMinimumHeight(60)
        exit_button.setMinimumHeight(60)

        exit_button.clicked.connect(self.close)

        layout.addWidget(title)
        layout.addWidget(status)
        layout.addStretch()
        layout.addWidget(start_button)
        layout.addWidget(settings_button)
        layout.addWidget(exit_button)

        central.setLayout(layout)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())