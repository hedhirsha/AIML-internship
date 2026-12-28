import patients
from doctors import add_doctor,display_doctor,search_doctor
import appointments as ap
from billing import generate_bill,display_bill

while True:
    print("\n....HOSPITAL MANAGEMENT")
    print("1.register_patient")
    print("2.display_patient")
    print("3.search_patient")
    print("4.update_patient")
    print("5.add_doctor")
    print("6.display_doctor")
    print("7.search_doctor")
    print("8.book_appointment")
    print("9.cancel_appointment")
    print("10.display_appointment")
    print("11.generate_bill")
    print("12.display_bill")
    print("13.exit")
    
    choice =int(input("Enter your choice "))
    if choice ==1:
        patients.register_patient()
    elif choice ==2:
        patients.display_patient()
    elif choice ==3:
        patients.search_patient()
    elif choice ==4:
        patients.update_patient()
    elif choice ==5:
        add_doctor()
    elif choice ==6:
        display_doctor()
    elif choice ==7:
        search_doctor()
    elif choice ==8:
        ap.book_appointment()
    elif choice ==9:
        ap.cancel_appointment()
    elif choice ==10:
        ap.display_appointment()
    elif choice ==11:
        generate_bill()
    elif choice ==12:
        display_bill()
    elif choice ==13:
        print("Closing hospital management system")
        break
    
    else:
        print("Invalid choice")