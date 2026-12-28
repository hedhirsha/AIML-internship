


loans = []

def calculate_loan(principal, rate, years):
    
    interest = (principal * rate * years) / 100
    total = principal + interest

    return interest, total


def apply_for_loan():
    
    customer_id = input("Enter customer ID: ")
    principal = float(input("Enter loan amount: "))
    rate = float(input("Enter annual interest rate: "))
    years = int(input("Enter loan period in years: "))

    if principal <= 0 or rate < 0 or years <= 0:
        print("Invalid loan details")
        return

    interest, total = calculate_loan(
        principal, rate, years
    )

    loans.append({
        "customer_id": customer_id,
        "principal": principal,
        "interest": interest,
        "total": total
    })

    print("Loan application successful")


def display_loan_details():
    
    for loan in loans:
        print(loan)
