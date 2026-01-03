class Transaction:
    def __init__(self, amount):
        self.amount = amount

    def is_valid(self):
        return self.amount > 0
