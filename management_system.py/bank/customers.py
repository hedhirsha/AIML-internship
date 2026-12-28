customers = []
 
def add_customer():
    customer_id=input("Enter customer id  ")
    name =input("Enter customer name ")
    phone =input("Enter phone number ")

    customers.append({"id":customer_id,"name":name,"phone":phone})

    print("Customer added successfully")

def display_customer():
    for customer in customers:
        print(customer)


def search_customer():
    customer_id=input("Enter customer id  ")

    for customer in customers:
        if customer["id"]==customer_id:
            print(customer)
            return

    print("Customer not found")

