balance = 5000
pin = 2510

def check_balance():
    
    if balance <=0:
        print("NO balance")
    else:
        print("The total balance amount in your account is ",balance)


def deposit_money():

    global balance

    amount = int(input("Enter the amount you want to deposit "))
    if amount < 0:
        print("invalid amount")
    else:
        balance += amount 
        print("The balance amount in your account is ",balance)

def withdraw_money():

    global balance

    withdraw_amount = int(input("Enter amount to withdraw : "))
    if withdraw_amount <= 0:
        print("invalid amount")
    elif withdraw_amount > balance:
        print("Insufficient balance")
    else:
        balance -= withdraw_amount
        print("Please collect your money")
        print("your balance amount in your account is ",balance)

def change_pin():

    global pin
    
    old_pin =int(input("Enter the old pin "))
    if old_pin == pin:
        new_pin = int(input("Enter new pin "))
        pin = new_pin
        print("Pin changed successfully")
    else:
        print("Incorrect pin")

while True:
    print("\n ......ATM MENU.......")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Change pin")
    print("5. exit")

    choice =int(input("Enter your choice : "))

    if choice ==1:
        check_balance()
    elif choice ==2:
        deposit_money()
    elif choice ==3:
        withdraw_money()
    elif choice == 4:
        change_pin()
    elif choice == 5:
        print("Thank you for using ATM")
        break

    else:
        print("invalid input")
