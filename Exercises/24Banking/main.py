from Bank import Bank
from BankError import BankError

#    1. Open account          5. Show balance
#    2. Deposit               6. Show statement
#    3. Withdraw              7. Show all accounts
#    4. Transfer              8. Apply monthly update
#    0. Exit
MENU = {"1": "Open account", "2": "Deposit", "3": "Withdraw", "4": "Transfer", "5": "Show balance",
        "6": "Show statement", "7": "Show all accounts", "8": "Apply monthly update", "0": "Exit"}
bank = Bank.from_lines(["savings,Farid,1234,500", "checking,Ali,0000,600"])


def main():
    is_running = True
    print(f"===========WELCOME TO THE {bank.BANK_NAME}===========")
    while is_running:
        show_menu()
        try:
            select = int(input("Select: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        try:
            match select:
                case 1:
                    open_account()
                case 2:
                    deposit()
                case 3:
                    withdraw()
                case 4:
                    transfer()
                case 5:
                    show_balance()
                case 6:
                    show_statement()
                case 7:
                    show_all_accounts()
                case 8:
                    monthly_update()
                case 0:
                    print("Good bye!")
                    is_running = False
                case _:
                    print("Please enter between 1-8 or 0")
        except (BankError, ValueError) as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            print("=" * 48)


def open_account():
    kind = input("Kind (savings/checking): ")
    owner = input("Owner: ")
    pin = input("PIN: ")
    initial_deposit = read_amount("Initial deposit: ")
    account = bank.open_account(kind, owner, pin, initial_deposit)
    print(f"Account opened: {account}")


def deposit():
    number = input("Account number: ")
    amount = read_amount("Deposit's amount: ")
    response = bank.deposit(number, amount)
    print(f"New balance: {response:.2f} AZN")


def withdraw():
    number = input("Account number: ")
    pin = input("PIN: ")
    amount = read_amount("Deposit's amount: ")
    response = bank.withdraw(number, pin, amount)
    print(f"Withdraw completed, new balance:{response:.2f} AZN")


def transfer():
    from_number = input("Your account number: ")
    to_number = input("Destination account's number: ")
    pin = input("PIN: ")
    amount = read_amount("Deposit's amount: ")
    response = bank.transfer(from_number, to_number, amount, pin)
    print(f"Transfer completed, your balance: {response:.2f} AZN")


def show_balance():
    number = input("Account number: ")
    pin = input("PIN: ")
    response = bank.balance_of(number, pin)
    print(f"You have {response:.2f} AZN")


def show_statement():
    number = input("Account number: ")
    pin = input("PIN: ")
    for line in bank.statement_of(number, pin):
        print(line)


def show_all_accounts():
    for account in bank.ranking():
        print(account)


def monthly_update():
    response = bank.apply_monthly_updates()
    for number, change in response.items():
        print(f"{number}: {change:.2f} AZN")


def show_menu():
    for i in range(1, 5):
        left = f"{i}. {MENU[str(i)]}"
        right = f"{i + 4}. {MENU[str(i + 4)]}"
        print(f"{left:<25}{right}")
    print(f"0. {MENU['0']}")


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Amount must be a number") from None


if __name__ == "__main__":
    main()
