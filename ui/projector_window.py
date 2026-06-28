from PySide6.QtWidgets import QWidget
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