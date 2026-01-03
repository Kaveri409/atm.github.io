from data.users_data import users

class Account:
    def __init__(self, card):
        self.card = card

    def withdraw(self, amount):
        if amount > 0 and users[self.card]["balance"] >= amount:
            users[self.card]["balance"] -= amount

    def deposit(self, amount):
        if amount > 0:
            users[self.card]["balance"] += amount

    def get_balance(self):
        return users[self.card]["balance"]
