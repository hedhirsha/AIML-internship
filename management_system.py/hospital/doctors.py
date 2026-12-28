doctors = []
def add_doctor():
    doctor_id=input("Enter doctor id ")
    name = input("Enter name ")
    specialisation =input("Enter specialisation ")

    doctors.append({"id":doctor_id,"name":name,"specialisation":specialisation})
    print("Doctor details are added successfully")

def display_doctor():
    for doctor in doctors:
        print(doctor)

def search_doctor():
    doctor_id =input("Enter doctor id ")
    for doctor in doctors:
        if doctor["id"]==doctor_id:
            print(doctor)
            return

    print("Doctor not found")    