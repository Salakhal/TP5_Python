# exceptions/montant_negatif_exception.py
from exceptions.transaction_exception import TransactionException

class MontantNegatifException(TransactionException):
    """Erreur levée quand le montant fourni est négatif."""
    def __init__(self, message="Montant négatif non autorisé."):
        super().__init__(message)
