import unittest
import os
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

class TestCSVReader(unittest.TestCase):

    def setUp(self):
        
        self.fichier_valide = "test_valide.csv"
        with open(self.fichier_valide, "w", encoding="utf-8") as f:
            f.write("1;Stylo;2.5\n")
            f.write("2;Cahier;5.0\n")
            f.write("3;Trousse;7.5\n")

        self.fichier_prix_texte = "test_prix_texte.csv"
        with open(self.fichier_prix_texte, "w", encoding="utf-8") as f:
            f.write("1;Stylo;2.5\n")
            f.write("2;Cahier;abc\n")
            f.write("3;Trousse;7.5\n")

        self.fichier_prix_negatif = "test_prix_negatif.csv"
        with open(self.fichier_prix_negatif, "w", encoding="utf-8") as f:
            f.write("1;Stylo;2.5\n")
            f.write("2;Cahier;-5\n")
            f.write("3;Trousse;7.5\n")

        self.fichier_ligne_invalide = "test_ligne_invalide.csv"
        with open(self.fichier_ligne_invalide, "w", encoding="utf-8") as f:
            f.write("1;Stylo\n")  # manque colonne
            f.write("2;Cahier;5.0;extra\n")  # colonne en trop

    def tearDown(self):
        
        for f in [self.fichier_valide, self.fichier_prix_texte, self.fichier_prix_negatif, self.fichier_ligne_invalide]:
            if os.path.exists(f):
                os.remove(f)

    def test_csv_valide(self):
        result = charger_csv(self.fichier_valide)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]["nom"], "Stylo")
        self.assertEqual(result[1]["prix"], 5.0)

    def test_fichier_introuvable(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("inexistant.csv")

    def test_prix_non_numerique(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier_prix_texte)

    def test_prix_negatif(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier_prix_negatif)

    def test_ligne_invalide(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier_ligne_invalide)


if __name__ == "__main__":
    unittest.main()
