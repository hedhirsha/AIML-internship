students =[]

def add_student():
    name =input("Enter student name : ")
    age = int(input("Enter age: " ))

    marks=[]
    for i in range(3):
        mark = int(input("Enter marks : "))
        marks.append(mark)

    student = {
        "Name":name,
        "Age":age,
        "Marks":tuple(marks)}

    students.append(student)
    print("Student added successfully")

def display_students():
    if len(students)==0:
        print("No students found")
    else:
        for student in students:
            print("Name :",student["Name"])
            print("Age :",student["Age"])
            print("Marks:",student["Marks"])
            print("Average Marks",sum(student["Marks"])/len(student["Marks"]))

def calculate_average(marks):
    return sum(marks)/len(marks)

def display_average():
    for student in students:
        avg = calculate_average(student["Marks"])
        print(student["Name"],"Average: ",avg)

def find_topper():
    if len(students)==0:
        print("No students found")
    else:
        topper = students[0]
        for student in students:
            if calculate_average(student["Marks"])> calculate_average(topper["Marks"]):
                topper = student
        print("Topper: ",topper["Name"])
        print("Average: ",calculate_average(topper["Marks"]))

while True:
    print("\n1.Add student")
    print("2.Display Student")
    print("3.Calculate Average")
    print("4.Find topper")
    print("5.exit")
    
    choice = int(input("Enter your choice"))
    
    if choice ==1:
        add_student()
    elif choice ==2:
        display_students()
    elif choice ==3:
       display_average()
    elif choice ==4:
        find_topper()
    elif choice ==5:
        print("Existing student management system")
        break
    else:
        print("invalid choice")
             
    
    
