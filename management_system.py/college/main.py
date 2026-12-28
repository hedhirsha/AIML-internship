import students
from faculty import add_faculty,display_faculty,search_faculty
import attendance as att
from result import add_result,display_result,find_topper

while True:
    print("\n ...COLLEGE MANAGEMENT....")
    print("1.add student")
    print("2.display student")
    print("3.search student")
    print("4.add faculty")
    print("5.display faculty")
    print("6.search faculty")
    print("7.add attendance")
    print("8.display attendance")
    print("9.count present")
    print("10.add result")
    print("11.display result")
    print("12.find topper")
    print("13.exit")

    choice =int(input("Enter your choice "))
    if choice ==1:
        students.add_students()
    elif choice ==2:
        students.display_students()
    elif choice ==3:
        students.search_student()
    elif choice ==4:
        add_faculty()
    elif choice ==5:
        display_faculty()
    elif choice ==6:
        search_faculty()
    elif choice ==7:
        att.mark_attendence()
    elif choice ==8:
        att.display_attendence()
    elif choice ==9:
        att.count_present()
    elif choice ==10:
        add_result()
    elif choice ==11:
        display_result()
    elif choice ==12:
        find_topper()
    elif choice ==13:
        print("Closing student management system")
        break

    else:
        print("Invalid choice")