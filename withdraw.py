def take_money(balance_of_user, transaction_history):
    amount = float(input("Enter withdrawal amount: "))
    if 0 < amount <= balance_of_user :
        balance_of_user -= amount
        transaction_history.append(f"Withdrew: Rs.{amount}")
    return balance_of_user