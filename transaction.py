# transaction.py
class Transaction:"""A class representing a financial transaction"""

    def __init__(self, amount, category, transaction_type, description=""):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type # 'income' or 'expense'
        self.description = description
    def __str__(self):
        return f"{ self.transaction_type.capitalize()}: ${self.amount} - {self.category}"
({self.description})"
