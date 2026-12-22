# Iranicart Bank

A simple console banking app written in Python, built while learning OOP, file handling and input validation.

## Features

- Create and delete accounts (name + card number)
- Deposit, withdraw and card-to-card transfer
- 4-digit PIN for every account (stored as a SHA-256 hash, never in plain text)
- 3 PIN attempts before an operation is cancelled
- Transaction history for each account (time, type, amount, balance after)
- Input validation: invalid numbers, zero/negative amounts, duplicate names or card numbers, unknown accounts
- Type `0` at any prompt to go back to the menu
- Data is saved between runs in text files

## Project structure

| File | Purpose |
|------|---------|
| `iranicart.py` | `AccountBank` class, PIN hashing, saving/loading accounts, transaction history |
| `variz_bardasht.py` | The interactive menu (run this file) |

`accounts.txt` and `history.txt` are created automatically on first use and are ignored by git.

## How to run

Requires Python 3.8+ (no extra packages).

```bash
git clone https://github.com/amirmahdi3969/bank_account.git
cd bank_account
python variz_bardasht.py
```

## Menu

```
<<<welcome to iranicart bank>>>
1. your cart information
2. variz be hesab        (deposit)
3. bardasht az hesab     (withdraw)
4. cart be cart          (transfer)
5. creat new account
6. delete account
7. khoroj az hesab       (exit)
8. tarikhche tarakonesh ha (history)
```

## Notes

This is a learning project. Data is stored in plain text files and PINs are hashed with SHA-256 without a salt, so it is not meant for real-world use.

## Ideas for the future

- Change-PIN option
- Store data in JSON or SQLite
- Unit tests with `pytest`
- A Streamlit web interface

## Author

Amirmahdi, computer engineering student, learning Python.
