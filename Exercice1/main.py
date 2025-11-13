# main.py
# Programme principal pour tester les exceptions et le logging

from compte_bancaire import CompteBancaire
from exceptions.solde_insuffisant_exception import SoldeInsuffisantException
from exceptions.montant_negatif_exception import MontantNegatifException
from exceptions.transaction_exception import TransactionException

def log_erreur(message):
    """Enregistre les erreurs dans un fichier log"""
    with open("erreurs.log", "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")

if __name__ == "__main__":
    try:
        compte = CompteBancaire("Alice", 100)
        compte.afficher()

        # Test dépôt négatif
        compte.deposer(-50)

        # Test retrait trop grand
        compte.retirer(200)

    except TransactionException as e:
        print("Erreur:", e)
        log_erreur(str(e))

    except Exception as e:
        print("Erreur inattendue:", e)
        log_erreur("Erreur inattendue: " + str(e))

    finally:
        print("Opération terminée.")
