# Project Report & Code Summary: ATM Management System (PS No.99)

**Problem Statement No.:** 99\
**Project Title:** ATM Management System\
**Implementation File:** `two.py`

---

## 1. Executive Summary

The **ATM Management System** is a command-line banking simulation written in Python 3. Designed to fulfill all specifications of PS No. 99, it demonstrates structured programming through modular functions, control flow (loops and conditionals), defensive error handling (`try-except`), and persistent flat-file storage (`atm.txt` and `transactions.csv`).

---

## 2. System Architecture & File Storage

To ensure portability across different working directories, `two.py` resolves file paths dynamically relative to its own location via `os.path.dirname(os.path.abspath(__file__))`:

* **`atm.txt` (Account State):** A plain-text file storing the user's 4-digit PIN on line 1 and the current account balance on line 2. If deleted or missing before a test run, `read_account_data()` automatically recreates it with the default values (`PIN: 1234`, `Balance: 10000.0`).
* **`transactions.csv` (Transaction Ledger):** A structured CSV file containing headers `Type`, `Amount`, and `Balance`. Every successful deposit or withdrawal appends a new row to this file immediately.

---

## 3. Code Breakdown by Module & Function

### Data Persistence Layer

* **`read_account_data()`**: Opens `atm.txt` inside a `try-except FileNotFoundError` block. Parses the stored PIN and floating-point balance, falling back to defaults (`1234` and `10000.0`) if the file is missing or malformed.
* **`write_account_data(pin, balance)`**: Writes the updated PIN and balance back to `atm.txt` immediately after any balance-altering transaction.
* **`read_transactions()`**: Reads `transactions.csv` using `csv.DictReader` and formats each row into `"<Type> <Amount> | Balance: <Balance>"` for display in the mini statement.
* **`append_transaction(tx_type, amount, balance)`**: Appends a single transaction entry to `transactions.csv`, initializing headers automatically if the file is new or empty.

### Core Banking Operations

* **`check_balance(balance)`**: Outputs the user's current available balance formatted as an integer (`Current Balance: <balance>`).
* **`deposit(pin, balance)`**: Prompts for a deposit amount, validates numeric input (`ValueError`) and positive value (`amount > 0`), updates the balance in `atm.txt`, and logs `"Deposit"` to `transactions.csv`.
* **`withdraw(pin, balance)`**: Prompts for a withdrawal amount, validates numeric input, ensures `amount > 0`, prevents overdrafts (`amount > balance`), updates `atm.txt`, and logs `"Withdraw"` to `transactions.csv`.
* **`mini_statement(transactions)`**: Displays an enumerated list of all recorded transactions or prints `"No recent transactions."` if the ledger is empty.

### Control Flow (`main()`)

1. **Authentication Loop:** Grants up to `attempts = 3` tries to match `pin_input == stored_pin`. Decrements attempts on failure and terminates execution with `"Account locked. Exiting..."` upon reaching zero.
2. **Interactive Menu Loop:** Runs an infinite `while True` loop presenting options `1` through `5`, reloading fresh account and transaction data from disk on every cycle, and handling non-integer menu entries cleanly.

---

## 4. Compliance Checklist

* \[x\] Written in a single Python 3 file (`two.py`) runnable from the console.
* \[x\] PIN verification enforced with a 3-attempt loop.
* \[x\] Modularized using dedicated functions for all four banking features.
* \[x\] Comprehensive `try-except` blocks handling invalid inputs and missing files.
* \[x\] Immediate file synchronization after every deposit and withdrawal.
