bills=[]

def calculate_bill(consultation,medicine,room):
    return consultation + medicine + room

def generate_bill():
    patient_id =input("Enter patient id ")
    consultation = float(input( "Enter consultation fee "))
    medicine= float(input( "Enter medicine fee "))
    room =  float(input( "Enter room fee "))
    total = calculate_bill(consultation,medicine,room)

    bills.append({"patient_id":patient_id,"total":total})
    print("Total bill : ",total)

def display_bill():
    for bill in bills:
        print(bill)


