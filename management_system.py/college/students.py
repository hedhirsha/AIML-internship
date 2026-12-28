students =[]

def add_students():
    name = input("Enter name ")
    roll = input("Enter roll no ")
    students.append({"name":name,"roll no": roll})
    print("student added successfully!")

def display_students():
    for  student in students:
        print(student)

def search_student():
    roll = input("Enter the roll number ")
    for  student in students:
        if student["roll no"]==roll:
            print(student)
            return 

    
    print("student not found")