from accounts import accounts

transactions = []
def deposit_money():
    acc_no =input("Enter your account number ")
    amount =float(input("Enter deposit amount "))

    for account in accounts:
        if account["acc_no"]==acc_no:
            if amount > 0:
                account["balance"]+=amount
                transactions.append(("Deposit ",acc_no,amount))
                print("Deposit successfullly")
                return

            else:
                print("Invalid amount")
                return
    print("Account not found ")

def withdraw_money():
    acc_no =input("Enter your account number ")
    amount =float(input("Enter withdraw amount "))

    for account in accounts:
        if account["acc_no"]==acc_no:

            if amount <= 0:
                print("Invalid amount")

            elif amount<=account["balance"]:
                account["balance"]-=amount
                transactions.append(("withdrawal ",acc_no,amount))
                print("withdrawal successfullly")
            
            else:
                print("Insufficient balance")
            return

    print("Account not found ")

def transfer_money():
   
    sender = input("Enter sender account: ")
    receiver = input("Enter receiver account: ")
    amount = float(input("Enter amount: "))

    sender_acc = None
    receiver_acc = None

    for account in accounts:
        if account["acc_no"] == sender:
            sender_acc = account
        if account["acc_no"] == receiver:
            receiver_acc = account

    if sender_acc is None or receiver_acc is None:
        print("Invalid account number")
    elif sender == receiver:
        print("Cannot transfer to the same account")
    elif amount <= 0:
        print("Invalid amount")
    elif amount > sender_acc["balance"]:
        print("Insufficient balance")
    else:
        sender_acc["balance"] -= amount
        receiver_acc["balance"] += amount
        transactions.append(("Transfer", sender, receiver, amount))
        print("Transfer successful")


def display_transactions():
    
    for transaction in transactions:
        print(transaction)

    


