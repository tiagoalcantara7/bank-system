import logging
from people import Customer
from account import Account


class Bank:
    """This class represents the bank and manages customers, accounts and transactions"""

    def __init__(self, name: str | None):
        self.name = name
        self.customers: list = []
        self.accounts: list = []
        self.agency: int = 2525

    def _is_not_auth(self, customer: Customer, account: Account) -> bool:
        """Checks whether the customer is authorized to perform a transaction"""

        logging.debug("Starting authentication process..")

        if not (
            customer in self.customers
            and account in self.accounts
            and account.agency == self.agency  
        ):
            logging.error("Unsuccessful authentication ❌")

            return True

        logging.info("Successful authentication ✅")

        return False

    def withdraw(self, customer: Customer, account: Account, value: float) -> float:
        """This method is responsible for the withdrawal"""

        if self._is_not_auth(customer, account):
            raise ValueError("Transaction denied, authentication failed!")

        return account.withdraw(value)  
    
    def deposit(self, customer: Customer, account: Account, value: float) -> None:
        """This method is responsible for the deposit"""

        if self._is_not_auth(customer, account):
            raise ValueError("Transaction denied, authentication failed!")

        account.deposit(value)  