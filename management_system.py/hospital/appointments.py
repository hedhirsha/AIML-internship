appointments =[]

def book_appointment():
    patient_id =input("Enter patient id ")
    doctor_id=input("Enter doctor id ")
    date =input("Enter appointment date ")
    
    appointments.append({"patient_id":patient_id,"doctor_id":doctor_id,"date":date})
    print("appointment booked sucessfully!")

def cancel_appointment():
    patient_id =input("Enter patient id ")

    for appointment in appointments:

        if appointment["patient_id"]==patient_id:
            appointments.remove(appointment)
            print("appointment cancelled")
            return

    print("patient not found")

def display_appointment():
    
    for appointment in appointments:
        print(appointment)
