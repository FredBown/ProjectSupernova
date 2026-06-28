import sys
from PySide6.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)

label = QLabel("Project Supernova\n\nVersion 0.1")
label.resize(400, 200)
label.show()

sys.exit(app.exec())