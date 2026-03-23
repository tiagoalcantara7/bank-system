import logging


def is_invalid(value: float) -> bool:
    """This function is responsible for validating the deposit or withdrawal amount"""

    logging.debug("Starting withdrawal or deposit validation process..")

    if not isinstance(value, (int, float)) or value <= 0:
        logging.error("User entered an invalid value ❌")

        return True

    logging.info("Successful validation ✅")
    return False


def check_deposit(method):
    """This decorator is responsible for checking the deposit amount"""

    def wrapper(self, deposit: float):
        logging.debug("Starting the process of checking the deposit amount")

        if is_invalid(deposit):
            raise ValueError("Deposit a valid amount")

        logging.info("Successful check ✅")

        return method(self, deposit)

    return wrapper


def check_withdrawal_from_checking_account(method):
    """This decorator is responsible for checking the withdrawal amount"""

    def wrapper(self, value: float):
        logging.debug("Starting the process of checking the withdrawal amount")

        if is_invalid(value):
            raise ValueError("Withdraw a valid amount")

        if value > self.balance + self.limit:
            logging.error("The amount was greater than the balance + limit")

            raise ValueError("Insufficient balance")

        logging.info("Successful check ✅")

        return method(self, value)

    return wrapper


def check_withdrawal_from_savings_account(method):
    """This decorator is responsible for checking whether the withdrawal is greater than the balance"""

    def wrapper(self, value: float):
        logging.debug(
            "Starting verification process if withdrawal is greater than balance"
        )

        if is_invalid(value):
            raise ValueError("Withdraw a valid amount")

        if value > self.balance:
            logging.error("The value was greater than the Balance")

            raise ValueError("Unavailable balance")

        logging.info("Successful check ✅")

        return method(self, value)

    return wrapper
