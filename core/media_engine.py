from pathlib import Path

from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class MediaEngine:
    def __init__(self, projector):
        self.projector = projector

    def show_image(self, image_path):
        image = QPixmap(str(Path(image_path)))

        if image.isNull():
            print(f"Could not load image: {image_path}")
            return

        scaled = image.scaled(
    self.projector.size(),
    Qt.KeepAspectRatio,
    Qt.SmoothTransformation,
)

        self.projector.label.setPixmap(scaled)