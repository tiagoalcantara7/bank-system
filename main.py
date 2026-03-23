"""This is a startup project for a Bank"""

import os
import logging
from people import Customer
from bank import Bank
from account import CheckingAccount
from dotenv import load_dotenv

logging.basicConfig(level=logging.DEBUG)

load_dotenv()


bank_name = os.getenv("BANK_NAME")

messi = Customer(name="Lionel Messi", age=25)
nubank = Bank(name=bank_name)
checking_account = CheckingAccount(
    agency=2525, account_number=454477, balance=3000, limit=1000
)


nubank.customers.append(messi)
nubank.accounts.append(checking_account)

nubank.withdraw(messi, checking_account, value=1000)
print(checking_account.balance)

nubank.deposit(messi, checking_account, 500)
print(checking_account.balance)

print(nubank.name)
