from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def main():
    chemin = "articles.csv"
    try:
        articles = charger_csv(chemin)
        print("Import réussi :", articles)
    except FichierIntrouvableException as e:
        print("Erreur : Fichier introuvable ->", e)
    except LigneInvalideException as e:
        print("Erreur de format dans le fichier ->", e)
    except PrixNegatifException as e:
        print("Erreur de prix invalide ->", e)
    except Exception as e:
        print("Erreur inattendue :", e)

if __name__ == "__main__":
    main()
