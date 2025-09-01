"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

accounts = {}

def create_account(account_number, name, **kwargs):
    """Create an account with optional features like overdraft_limit."""
    if account_number not in accounts:
        accounts[account_number] = {
            "name": name,
            "balance": 0.0,
            "overdraft_limit": kwargs.get("overdraft_limit", 0.0)
        }
        return f"Account {account_number} created for {name}."
    else:
        return f"Account {account_number} already exists."

def deposit(account_number, *amounts):
    """Deposit money into account."""
    if account_number in accounts:
        total_amount = sum(amounts)
        accounts[account_number]["balance"] += total_amount
        return f"Deposited {total_amount} into {accounts[account_number]['name']}'s account."
    else:
        return "Account not found!"

def withdraw(account_number, amount):
    """Withdraw money if balance is sufficient."""
    if account_number in accounts:
        if accounts[account_number]["balance"] + accounts[account_number]["overdraft_limit"] >= amount:
            accounts[account_number]["balance"] -= amount
            return f"Withdrew {amount} from {accounts[account_number]['name']}'s account."
        else:
            return "Insufficient funds."
    else:
        return "Account not found!"

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts."""
    if from_acc in accounts and to_acc in accounts:
        if accounts[from_acc]["balance"] + accounts[from_acc]["overdraft_limit"] >= amount:
            accounts[from_acc]["balance"] -= amount
            accounts[to_acc]["balance"] += amount
            return f"Transferred {amount} from {accounts[from_acc]['name']}'s'] account to {accounts[to_acc]['name']}'s account."
        else:
            return "Insufficient funds."
    else:
        return "One or both accounts not found."

print(create_account("12345", "John Doe"))
print(create_account("67890", "Jane Doe", overdraft_limit=1000.0))
print(deposit("12345", 1000.0, 500.0))
print(withdraw("12345", 200.0))
print(transfer("12345", "67890", 300.0))
print(accounts)