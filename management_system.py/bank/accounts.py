accounts=[]

def create_account():
    acc_no =input("Enter your account number ")
    name =input("Enter account holder name ")
    balance =float(input("Enter initial balance  "))

    if balance <= 0:
        print("Invalid initial balance")
        return

    accounts.append({"acc_no":acc_no,"name":name,"balance":balance})    
    
    print("Account created successfully")

def display_account():
    for account in accounts:
        print(account)

def check_balance():
    acc_no =input("Enter your account number ")
    for account in accounts:
        if account["acc_no"]==acc_no:
            print("Balance: ",account["balance"])
            return
    print("Account not found")

def close_account():
    acc_no =input("Enter your account number ")
    for account in accounts:
        if account["acc_no"]==acc_no:
            accounts.remove(account)
            print("Account closed successfully")
            return
    print("Acount not found")

