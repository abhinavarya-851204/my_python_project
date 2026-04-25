def add_money(balance_of_user, transaction_history):
    amount = float(input("Enter deposit amount: "))
    if amount > 0:
        balance_of_user += amount
        transaction_history.append(f"Deposited: Rs.{amount}")
    return balance_of_user