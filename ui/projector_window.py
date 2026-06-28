from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtGui import QColor, QPalette
from PySide6.QtCore import Qt


class ProjectorWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Projector")

        palette = self.palette()
        palette.setColor(QPalette.Window, QColor("black"))
        self.setPalette(palette)
        self.setAutoFillBackground(True)

        self.setWindowFlags(Qt.Window)

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        # Image display
        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)

        # Placeholder for future video playback
        self.video_widget = QWidget()
        self.video_widget.hide()

        layout.addWidget(self.label)
        layout.addWidget(self.video_widget)

        self.setLayout(layout)