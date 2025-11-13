from datetime import datetime

class Logger:
    def __init__(self, fichier):
        self.fichier = fichier

    def log(self, message):
        with open(self.fichier, "a", encoding="utf-8") as f:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{date}] {message}\n")
