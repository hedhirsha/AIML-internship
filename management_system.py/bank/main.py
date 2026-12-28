
import accounts
from customers import add_customer, display_customer, search_customer
import transactions as tr
from loans import apply_for_loan, calculate_loan, display_loan_details


while True:
    print("\n--- BANK MANAGEMENT ---")
    print("1. Create Account")
    print("2. Display Account")
    print("3. Check Balance")
    print("4. Close Account")
    print("5. Add Customer")
    print("6. Display Customer")
    print("7. Search Customer")
    print("8. Deposit Money")
    print("9. Withdraw Money")
    print("10. Transfer Money")
    print("11. Display Transactions")
    print("12. Apply for Loan")
    print("13. Calculate Loan")
    print("14. Display Loan Details")
    print("15. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        accounts.create_account()
    elif choice == 2:
        accounts.display_account()
    elif choice == 3:
        accounts.check_balance()
    elif choice == 4:
        accounts.close_account()
    elif choice == 5:
        add_customer()
    elif choice == 6:
        display_customer()
    elif choice == 7:
        search_customer()
    elif choice == 8:
        tr.deposit_money()
    elif choice == 9:
        tr.withdraw_money()
    elif choice == 10:
        tr.transfer_money()
    elif choice == 11:
        tr.display_transactions()
    elif choice == 12:
        apply_for_loan()
    elif choice == 13:
        principal = float(input("Enter loan amount: "))
        rate = float(input("Enter interest rate: "))
        years = int(input("Enter years: "))

        interest, total = calculate_loan(
            principal, rate, years
        )

        print("Interest:", interest)
        print("Total amount:", total)

    elif choice == 14:
        display_loan_details()
    elif choice == 15:
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice")
