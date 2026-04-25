import statement
import deposits
import balance
import withdraw

def main():
    balance_of_user = 0.00
    transaction_history = []
    
    while True:
        print("\n<<< State Bank Of India >>>")
        print("\n=== Select Transactions ===")
        print("1. Display Balance\n2. Deposit\n3. Withdraw\n4. Statement\n5. Exit")
        choice = input("Select: ")
        
        if choice == '1':
            balance.show_balance(balance_of_user)
        elif choice == '2':
            balance_of_user = deposits.add_money(balance_of_user, transaction_history)
        elif choice == '3':
            balance_of_user = withdraw.take_money(balance_of_user, transaction_history)
        elif choice == '4':
            statement.show_statement(transaction_history)
        elif choice == '5':
            break

main()