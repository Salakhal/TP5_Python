import csv
import os
from datetime import datetime

class CsvException(Exception):
    pass

class FichierIntrouvableException(CsvException):
    pass

class LigneInvalideException(CsvException):
    pass

class PrixNegatifException(CsvException):
    pass

class Logger:
    def __init__(self, fichier):
        self.fichier = fichier

    def log(self, message):
        with open(self.fichier, "a") as f:
            f.write(f"{datetime.now()} - {message}\n")

logger = Logger("erreurs.log")

def charger_csv(chemin):
    if not os.path.exists(chemin):
        logger.log(f"Fichier introuvable: {chemin}")
        raise FichierIntrouvableException(f"Fichier introuvable: {chemin}")

    articles = []
    with open(chemin, newline='', encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        for i, ligne in enumerate(reader, start=1):
            if not ligne or all(not cell.strip() for cell in ligne):
                continue
            if len(ligne) != 3:
                logger.log(f"Ligne {i} invalide: {ligne}")
                raise LigneInvalideException(f"Ligne {i} invalide: {ligne}")
            id_, nom, prix = ligne
            try:
                prix_float = float(prix)
                if prix_float <= 0:
                    logger.log(f"Ligne {i} prix négatif ou nul: {prix}")
                    raise PrixNegatifException(f"Ligne {i} prix négatif ou nul: {prix}")
            except ValueError:
                logger.log(f"Ligne {i} prix non numérique: {prix}")
                raise PrixNegatifException(f"Ligne {i} prix non numérique: {prix}")
            articles.append({"id": id_.strip(), "nom": nom.strip(), "prix": prix_float})
    return articles
