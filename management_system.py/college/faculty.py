faculty =[]

def add_faculty():
    name = input("Enter the name of faculty : ")
    subject = input("Enter the subject : ")
    faculty.append({"name":name,"subject":subject})

def display_faculty():
    for teacher in faculty:
        print(teacher)

def search_faculty():
    name = input("Enter the name of the faculty : ")
    for teacher in faculty:
        if teacher["name"].lower()==name.lower():
            print(teacher)
            return

print("faculty not found")