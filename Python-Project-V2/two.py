import csv
import os

# Get the exact folder where this Python script is saved
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "atm.txt")
TRANSACTIONS_FILE = os.path.join(BASE_DIR, "transactions.csv")


def read_account_data():
  try:
    with open(FILENAME, "r") as f:
      lines = [line.strip() for line in f.readlines()]
  except FileNotFoundError:
    print("The file atm.txt is missing from the folder!")
    print()
    print("Creating a file.....")
    print("Setting the default value.......")
    print()
    stored_pin = "1234"
    balance = 10000.0
    write_account_data(stored_pin, balance)
    return stored_pin, balance

  if len(lines) < 2:
    return "1234", 10000.0

  stored_pin = lines[0]
  try:
    balance = float(lines[1])
  except ValueError:
    balance = 10000.0

  return stored_pin, balance


def write_account_data(pin, balance):
  with open(FILENAME, "w") as f:
    f.write(f"{pin}\n")
    f.write(f"{balance}\n")


def read_transactions():
  transactions = []
  if not os.path.exists(TRANSACTIONS_FILE):
    with open(TRANSACTIONS_FILE, "w", newline="") as f:
      writer = csv.writer(f)
      writer.writerow(["Type", "Amount", "Balance"])
    return transactions

  with open(TRANSACTIONS_FILE, "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
      try:
        tx_type = row["Type"]
        amount = int(float(row["Amount"]))
        bal = int(float(row["Balance"]))
        transactions.append(f"{tx_type} {amount} | Balance: {bal}")
      except (KeyError, ValueError):
        continue

  return transactions


def append_transaction(tx_type, amount, balance):
  file_exists = os.path.exists(TRANSACTIONS_FILE)
  with open(TRANSACTIONS_FILE, "a", newline="") as f:
    writer = csv.writer(f)
    if not file_exists or os.path.getsize(TRANSACTIONS_FILE) == 0:
      writer.writerow(["Type", "Amount", "Balance"])
    writer.writerow([tx_type, int(amount), int(balance)])


def check_balance(balance):
  print(f"Current Balance: {int(balance)}")


def deposit(pin, balance):
  try:
    amount_str = input("Amount: ")
    amount = float(amount_str)
    if amount <= 0:
      print("Invalid amount. Please enter a value greater than zero.")
      return balance

    balance += amount
    write_account_data(pin, balance)
    append_transaction("Deposit", amount, balance)
    print(f"Deposit successful. New Balance: {int(balance)}")
  except ValueError:
    print("Invalid amount. Please enter numbers only.")
  except Exception as e:
    print(f"An error occurred: {e}")
  return balance


def withdraw(pin, balance):
  try:
    amount_str = input("Amount: ")
    amount = float(amount_str)
    if amount <= 0:
      print("Invalid amount. Please enter a value greater than zero.")
      return balance
    if amount > balance:
      print("Insufficient balance.")
      return balance

    balance -= amount
    write_account_data(pin, balance)
    append_transaction("Withdraw", amount, balance)
    print(f"Withdrawal successful. New Balance: {int(balance)}")
  except ValueError:
    print("Invalid amount. Please enter numbers only.")
  except Exception as e:
    print(f"An error occurred: {e}")
  return balance


def mini_statement(transactions):
  if not transactions:
    print("No recent transactions.")
  else:
    for i, tx in enumerate(transactions, 1):
      print(f"{i}. {tx}")


def main():
  stored_pin, balance = read_account_data()

  attempts = 3
  login_successful = False
  while attempts > 0:
    pin_input = input("PIN: ")
    if pin_input == stored_pin:
      print("Login successful")
      login_successful = True
      break
    else:
      attempts -= 1
      if attempts > 0:
        print(f"Invalid PIN. Attempts left: {attempts}")
      if attempts == 0:
        print("Account locked. Exiting...")

  if not login_successful:
    return

  while True:
    print("\n--- ATM Menu ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Mini Statement")
    print("5. Exit")
    stored_pin, balance = read_account_data()
    transactions = read_transactions()
    try:
      choice = int(input("Menu option: "))
      if choice == 1:
        check_balance(balance)
      elif choice == 2:
        balance = deposit(stored_pin, balance)
      elif choice == 3:
        balance = withdraw(stored_pin, balance)
      elif choice == 4:
        mini_statement(transactions)
      elif choice == 5:
        print("Exiting... Thank you!")
        break
      else:
        print("Invalid menu option. Please choose between 1 and 5.")
    except ValueError:
      print("Invalid input. Please enter numbers only.")


if __name__ == "__main__":
  main()