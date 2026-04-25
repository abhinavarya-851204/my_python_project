def show_statement(transaction_history):
    if not transaction_history:
        print("Empty history.")
    else:
        for record in transaction_history:
            print(record)