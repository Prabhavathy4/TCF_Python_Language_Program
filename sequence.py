# Program: Store and display student names using list (sequence)

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    students.append(name)

print("\nList of Students:")
for s in students:
    print(s)
