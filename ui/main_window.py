from pathlib import Path

from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
)
from PySide6.QtCore import Qt

from ui.projector_window import ProjectorWindow
from core.media_engine import MediaEngine
from core.show_manager import ShowManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Project Supernova")
        self.resize(500, 500)

        self.projector = None

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()

        title = QLabel("PROJECT SUPERNOVA")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:28px; font-weight:bold;")

        status = QLabel("Status: READY")
        status.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Start Show")
        self.exit_button = QPushButton("Exit")

        self.start_button.setMinimumHeight(60)
        self.exit_button.setMinimumHeight(60)

        self.start_button.clicked.connect(self.start_show)
        self.exit_button.clicked.connect(self.close)

        layout.addWidget(title)
        layout.addWidget(status)
        layout.addStretch()
        layout.addWidget(self.start_button)
        layout.addWidget(self.exit_button)

        central.setLayout(layout)

    def start_show(self):
        screens = QGuiApplication.screens()

        self.projector = ProjectorWindow()

        if len(screens) > 1:
            second = screens[1]
            self.projector.setGeometry(second.geometry())
            self.projector.showFullScreen()
        else:
            self.projector.resize(800, 450)
            self.projector.show()

        engine = MediaEngine(self.projector)

        show = ShowManager(
            Path(__file__).resolve().parent.parent
            / "shows"
            / "default_show.json"
        )

        background = show.first_background()

        image = (
            Path(__file__).resolve().parent.parent
            / "media"
            / "backgrounds"
            / background["file"]
        )

        engine.show_image(image)