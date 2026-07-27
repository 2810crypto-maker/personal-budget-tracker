# budget.py

from transaction import Transaction

class Budget:
  """A class to manage the user's budget."""

    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
    def get_balance(self):
        balance = 0
        for t in self.transactions:
           if t.transaction_type == 'income':
               balance += t.amount
           elif t.transaction_type == 'expense':
               balance -= t.amount
        return balance
