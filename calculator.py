def addition():
    a= float(input("Enter first number "))
    b= float(input("Enter second number "))
    print("Result ",a+b)

def subtraction():
    a= float(input("Enter first number "))
    b= float(input("Enter second number "))
    print("Result ",a-b)

def multiplication():
    a= float(input("Enter first number "))
    b= float(input("Enter second number "))
    print("Result ",a*b)

def division():
    a= float(input("Enter first number "))
    b= float(input("Enter second number "))
    if b!= 0:
        print("Result ",a/b)
    else:
        print("\n division by zero error")

while True:
    print("\n....calculator menu.....")
    print("1. addition")
    print("2.subtraction")
    print("3.multiplication")
    print("4.division")
    print("5.exit")

    choice = int(input("Enter your choice "))
    if choice ==1:
        addition()
    elif choice ==2:
        subtraction()
    elif choice ==3:
        multiplication()
    elif  choice ==4:
        division()
    elif choice ==5:
        print("Calculator closed")
        break

    else:
        print("invalid choice")


