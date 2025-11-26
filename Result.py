students = {}

def add_student(name, marks):
    students[name] = marks

def topper():
    if not students:
        return "No data"
    name = max(students, key=students.get)
    return name, students[name]

def failures(pass_mark=40):
    return [name for name, m in students.items() if m < pass_mark]

def average():
    return sum(students.values()) / len(students)

while True:
    print("\n1.Add\n2.Topper\n3.Failed\n4.Average\n5.Exit")
    c = input("Choice: ")

    if c == "1":
        add_student(input("Name: "), int(input("Marks: ")))
    elif c == "2":
        print("Topper:", topper())
    elif c == "3":
        print("Failed:", failures())
    elif c == "4":
        print("Average Marks:", average())
    else:
        break
