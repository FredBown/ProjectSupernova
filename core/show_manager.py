import json
from pathlib import Path


class ShowManager:
    def __init__(self, show_file):
        self.show_file = Path(show_file)

        with open(self.show_file, "r") as f:
            self.show = json.load(f)

    def first_background(self):
        return self.show["backgrounds"][0]