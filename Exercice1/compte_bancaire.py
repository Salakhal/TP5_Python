# compte_bancaire.py
# Classe CompteBancaire avec gestion avancée des exceptions et logs

from exceptions.solde_insuffisant_exception import SoldeInsuffisantException
from exceptions.montant_negatif_exception import MontantNegatifException

class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant):
        """Ajoute un montant positif au solde"""
        if montant <= 0:
            raise MontantNegatifException()
        self.solde += montant
        print(f"{montant}€ déposés sur le compte de {self.nom}.")

    def retirer(self, montant):
        """Retire un montant si le solde est suffisant"""
        if montant <= 0:
            raise MontantNegatifException("Le montant du retrait doit être positif.")
        if montant > self.solde:
            raise SoldeInsuffisantException()
        self.solde -= montant
        print(f"{montant}€ retirés du compte de {self.nom}.")

    def afficher(self):
        """Affiche les informations du compte"""
        print(f"Compte: {self.nom}, Solde: {self.solde}€")
