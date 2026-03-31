students = []

def calculate_grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "D"

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    grade = calculate_grade(marks)

    students.append({"name": name, "marks": marks, "grade": grade})
    save_students()
    print("Student added successfully!\n")

def viwe_students():
    if len(students) == 0:
        print("No students found.\n")
        return

    print("\nStudent List")
    print("--------------")

    for s in students:
        print(s["name"],"-", s["marks"],"-", s["grade"])

    print()

def calculate_average():
    if len(students) == 0:
        print("No data available\n")
        return

    total = 0

    for s in students:
        total += s["marks"]

    avg = total/len(students)
    print("Average Marks:",avg,"\n")

def top_student():
    if len(students) == 0:
        print("No data available\n")
        return

    top = students[0]

    for s in students:
        if s["marks"] > top["marks"]:
            top = s

    print("top student: ", top["name"],"-", top["marks"],"\n")

def save_students():
    file = open("students.txt","w")

    for s in students:
        line = s["name"]+","+str(s["marks"])+","+s["grade"]+"\n"
        file.write(line)

    file.close()

def load_students():
    try:
        file = open("students.txt","r")

        for line in file:
            name, marks, grade = line.strip().split(",")

            students.append({
                "name": name,
                "marks": int(marks),
                "grade": grade
            })
        
        file.close()
    
    except FileNotFoundError:
        pass

load_students()

while True:
    print("-----Student Result System-----")
    print("1 - Add Student")
    print("2 - View Student")
    print("3 - Calculate Average")
    print("4 - Show Top Student")
    print("5 - Exit")

    choice = input("Enter Choice:")

    if choice == "1":
        add_student()
    elif choice == "2":
        viwe_students()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        top_student()
    elif choice == "5":
        print("GoodBye")
        break
    else:
        print("Invalid choice\n")
