attendence_records =[]

def mark_attendence():
    name = input("Enter the name of the student: ")
    status =input("Enter the status : ")

    attendence_records.append({"name":name,"status":status})
    print("present marked")

def display_attendence():
    for record in attendence_records:
        print(record)

def count_present():
    count = 0
    for record in attendence_records:
        if record["status"].lower() =="present":
            count+=1

    print("present count: ",count)