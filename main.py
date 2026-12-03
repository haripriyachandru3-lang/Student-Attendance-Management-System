total_students = int(input("Enter number of students: "))

names = []
attendance = []

total_present = 0
total_absent = 0

for i in range(total_students):

    name = input(f"\nEnter name of student {i+1}: ")
    status = input("Enter attendance (P/A): ").upper()

    names.append(name)
    attendance.append(status)

    if status == "P":
        total_present += 1
    elif status == "A":
        total_absent += 1

print("\n----- Attendance Report -----")

for i in range(total_students):

    if attendance[i] == "P":
        print(names[i], ": Present")
    elif attendance[i] == "A":
        print(names[i], ": Absent")

attendance_percentage = (total_present / total_students) * 100

print("\nTotal Students :", total_students)
print("Total Present  :", total_present)
print("Total Absent   :", total_absent)
print("Attendance Percentage :", format(attendance_percentage, ".2f"), "%")
