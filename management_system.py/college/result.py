results =[]

def add_result():
    roll = input("Enter the roll number ")
    mark =int(input("Enter the mark "))

    results.append({"roll":roll,"mark":mark})
    print("result added")

def display_result():
    for result in results:
        print(result)

def find_topper():
    if len(results) ==0:
        print("no results found")
    else:
        topper = max(results,key=lambda x:x["mark"])
        print("Topper: ",topper)