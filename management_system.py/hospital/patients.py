patients =[]

def register_patient():
    patient_id =input("Enter patient id ")
    name = input("Enter name ")
    age = int(input("Enter patient age "))
    disease = input("Enter disease ")

    patients.append({"id":patient_id,"name":name,"age":age,"disease":disease})

    print("patient registered sucessfully")

def display_patient():
    for patient in patients:
        print(patient)

def search_patient():
    patient_id = input("enter patient id ")
    for patient in patients:
        if patient["id"]==patient_id:
            print(patient)
            return

    print("patient not found")

def update_patient():
    patient_id=input("Enter patient id ")
    for patient in patients:
        if patient["id"]==patient_id:
            patient["disease"]=input("Enter disease  ")
            print("Patient updated sucessfully")
            return

    print("Patient not found")
        