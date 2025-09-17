students={}
roll_counter=0

def add_student():
    global roll_counter
    roll_counter+=1
    roll=str(roll_counter)

    name=input("enter name:")
    age=int(input("enter age:"))
    course=input("enter course:")
    marks=float(input("enter marks:"))

    students[roll]={
        "name":name,
        "age":age,
        "course":course,
        "marks":marks
        }
    print(f"student added successfully with roll no:{roll}")


def view_students():
    if not students:
        print("no student records available")
        return
    for roll,data in students.items():
        print(f'\nRoll:{roll},Name:{data['name']},Age:{data['age']},Course: {data['course']}, Marks: {data['marks']}')


def search_student():
    roll = input("enter a roll number to search:")
    if roll in students:
        data=students[roll]
        print(f'\nRoll:{roll},Name:{data['name']},Age:{data['age']},Course: {data['course']}, Marks: {data['marks']}')
    else:
        print("student not found!")

def update_student():
    roll=input("enter roll number to update:")
    if roll in students:
        print("enter new details (leave black to leave ols value):")
        name=input(f"Name({students[roll]['name']}):") or students[roll]['name']
        age = input(f"Age ({students[roll]['age']}): ") or students[roll]['age']
        course = input(f"Course ({students[roll]['course']}): ") or students[roll]['course']
        marks = input(f"Marks ({students[roll]['marks']}): ") or students[roll]['marks']
        
        students[roll] = {
            "name": name,
            "age": int(age),
            "course": course,
            "marks": float(marks)
        }
        print("✅ Student updated successfully!")
    else:
        print("❌ Student not found!")


def delete_student():
    roll=input("enter roll number to delete:")
    if roll in students:
        del students[roll]
        print("student deleted successfully")
    else:
        print("student not found")

while True:
    print("\n----student Mnagement system----")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice=input("enter choice:")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")

