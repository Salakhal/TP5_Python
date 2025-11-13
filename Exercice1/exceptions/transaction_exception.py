# exceptions/transaction_exception.py
# Classe de base pour toutes les exceptions financières

class TransactionException(Exception):
    """Exception de base pour toutes les erreurs liées aux transactions."""
    def __init__(self, message="Erreur de transaction."):
        super().__init__(message)
