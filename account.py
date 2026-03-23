import logging
from abc import ABC, abstractmethod
from utilities import (
    check_withdrawal_from_checking_account,
    check_deposit,
    check_withdrawal_from_savings_account,
)


class Account(ABC):
    """Abstract class of bank accounts"""

    def __init__(self, agency: int, account_number: int, balance: float):
        self.agency = agency
        self.account_number = account_number
        self.balance = balance

    @abstractmethod
    def withdraw(self, value: float) -> float: ...

    @check_deposit
    def deposit(self, deposit: float) -> None:
        """Method responsible for deposit"""

        logging.debug("Starting deposit process..")

        self.balance += deposit

        logging.info("Successful deposit ✅")


class CheckingAccount(Account):
    """Class responsible for the Checking Account"""

    def __init__(self, agency: int, account_number: int, balance: float, limit: float):
        super().__init__(agency, account_number, balance)
        self.limit = limit

    @check_withdrawal_from_checking_account
    def withdraw(self, value: float) -> float:
        """Method responsible for withdrawing from the Checking account"""

        logging.debug("Initiating withdrawal process from checking account")

        self.balance -= value

        logging.info("Withdrawal from checking account successful ✅")

        return self.balance


class SavingsAccount(Account):
    """Class responsible for the Savings Account"""

    def __init__(self, agency: int, account_number: int, balance: float):
        super().__init__(agency, account_number, balance)

    @check_withdrawal_from_savings_account
    def withdraw(self, value: float) -> float:
        """Method responsible for withdrawing from the Savings Account"""

        logging.debug("Initiating the withdrawal process from savings account...")

        self.balance -= value

        logging.info("Withdrawal from savings account was successful ✅")

        return self.balance
