# exceptions/solde_insuffisant_exception.py
from exceptions.transaction_exception import TransactionException

class SoldeInsuffisantException(TransactionException):
    """Erreur levée quand le solde est insuffisant pour effectuer un retrait."""
    def __init__(self, message="Solde insuffisant pour ce retrait."):
        super().__init__(message)
