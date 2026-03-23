# Bank System

A beginner project I built to practice OOP in Python. Covers basic banking operations like withdrawals and deposits with account authentication.

## About

I made this to practice OOP concepts like abstract classes, inheritance and decorators. The system supports checking and savings accounts, validates transactions and handles authentication before any operation.

## Project Structure

```
bank-system/
├── main.py          # Entry point
├── people.py        # Person and Customer classes
├── account.py       # Account, CheckingAccount and SavingsAccount classes
├── bank.py          # Bank class (main system)
├── utilities.py     # Decorators and validation helpers
├── requirements.txt # Dependencies
├── .env.example     # Environment variables example
└── .gitignore
```

## How to Run

```bash
git clone https://github.com/tiagoalcantara7/bank-system.git
cd bank-system
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env   # Mac/Linux
copy .env.example .env # Windows
python main.py
```

## Stack

- Python 3.12+
- python-dotenv
- logging
- ABC

## What I practiced

- Abstract classes and inheritance
- Encapsulation with `@property` and `@setter` for data validation
- Abstract methods to enforce interface contracts
- Decorators for transaction validation
- Composition — Bank holds customers and accounts
- Type hints throughout the codebase
- Docstrings on classes and functions
- Logging with different levels
- Environment variables with dotenv
