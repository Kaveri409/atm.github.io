from bank.account import Account
from data.users_data import users

class ATM:
    def validate_user(self, card, pin):
        return card in users and users[card]["pin"] == pin

    def withdraw(self, card, amount):
        account = Account(card)
        account.withdraw(amount)

    def deposit(self, card, amount):
        account = Account(card)
        account.deposit(amount)

    def get_balance(self, card):
        account = Account(card)
        return account.get_balance()
