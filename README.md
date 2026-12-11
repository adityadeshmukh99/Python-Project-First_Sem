# ATM Management System

A menu-driven console-based **ATM Management System** built in Python 3. This project simulates core banking operations—including PIN verification, balance inquiries, deposits, withdrawals, and mini-statement generation—with persistent file handling and robust exception management.

---

## Student Details
 - **Name** - Aditya Deshmukh
 - **Section** - K
 - **ERP** - RU-26-01618
   
---

## Problem Statement

Create a menu-driven ATM simulation where a user logs in with a PIN and can check balance, deposit, withdraw, and view a mini statement. Account data and transactions are stored in a file.

* **Language:** Python 3
* **Core Concepts:** Conditions, Loops, Functions, Exceptions (`try-except`), File Handling (`txt` & `csv`)
* **Default Credentials:** PIN `1234` | Opening Balance `10000` (auto-initialized in `atm.txt`)

---

## Features & Bare Minimum Requirements

1. **Single-File Python 3 Console Application:** Lightweight implementation using only standard libraries (`os`, `csv`).
2. **Secure PIN Authentication:** Verifies user PIN with a maximum of **3 attempts** using a `while` loop before locking the account.
3. **Modular Banking Functions:** Dedicated functions for `check_balance()`, `deposit()`, `withdraw()`, and `mini_statement()`.
4. **Exception & Input Handling:** Gracefully catches non-numeric inputs (`ValueError`), negative/zero amounts, overdraft attempts, and missing files (`FileNotFoundError`) using `try-except` blocks.
5. **Real-Time File Persistence:** Automatically updates the balance in `atm.txt` and appends transaction records to `transactions.csv` after every operation.

---

## Project Structure

```text
├── two.py             # Main ATM Management System script
├── atm.txt            # Stores the user PIN and current account balance
└── transactions.csv   # Stores the transaction history (Type, Amount, Balance)
```

---

## How to Run

1. Ensure **Python 3.x** is installed on your system.
2. Open a terminal or command prompt in the project directory.
3. Execute the script:

   ```bash
   python two.py
   ```
4. Log in using the default PIN (`1234`). *(Note: If `atm.txt` is missing, the program automatically creates it with PIN `1234` and balance `10000`.)*

---

## Verified Test Cases

| Test Case | Scenario | Sample Input | Expected Output |
| :--- | :--- | :--- | :--- |
| **Test Case 1** | Normal Input (Deposit) | PIN: `1234`<br>Option: `2`<br>Amount: `5000` | `Login successful`<br>`Deposit successful. New Balance: 15000` |
| **Test Case 2** | Boundary / Minimum Input | PIN: `1234`<br>Option: `3`<br>Amount: `10000` | `Withdrawal successful. New Balance: 0` |
| **Test Case 3** | Invalid PIN (Account Lockout) | PIN: `1111`, `2222`, `3333` | `Invalid PIN. Attempts left: 2`<br>`Invalid PIN. Attempts left: 1`<br>`Account locked. Exiting...` |
| **Test Case 4** | Invalid Amount & Mini Statement | PIN: `1234`<br>(a) Option `3`: `abc`<br>(b) Option `3`: `2000`<br>(c) Option `4` | (a) `Invalid amount. Please enter numbers only.`<br>(b) `Withdrawal successful. New Balance: 8000`<br>(c) `1. Withdraw 2000 \| Balance: 8000` |
