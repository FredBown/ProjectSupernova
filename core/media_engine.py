from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap


class MediaEngine:
    def __init__(self, projector):
        self.projector = projector
        self.images = []
        self.current = 0

        self.timer = QTimer()
        self.timer.timeout.connect(self.next_image)

    def load_folder(self, folder):
        folder = Path(folder)

        extensions = ("*.png", "*.jpg", "*.jpeg")

        self.images = []

        for ext in extensions:
            self.images.extend(sorted(folder.glob(ext)))

        print(f"Looking in: {folder}")
        print(f"Loaded {len(self.images)} images.")

        for img in self.images:
           print(img)

    def start_playlist(self, interval=5000):
        if not self.images:
            print("No images found.")
            return

        self.current = 0
        self.show_current()
        self.timer.start(interval)

    def show_current(self):
        image = QPixmap(str(self.images[self.current]))

        scaled = image.scaled(
            self.projector.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )

        self.projector.label.setPixmap(scaled)

        print(f"Showing {self.images[self.current].name}")

    def next_image(self):
        self.current = (self.current + 1) % len(self.images)
        self.show_current()