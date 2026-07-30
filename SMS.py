import csv
class Student:
    total_students = 0

    def __init__(self, name, father_name, age, roll_no, semester, cgpa, attendance, location):
        self.name = name
        self.father_name = father_name
        self.age = age
        self.roll_no = roll_no
        self.semester = semester
        self.cgpa = cgpa
        self.attendance = attendance
        self.location = location

        Student.total_students += 1


    def Calculate_Grade(self):
        if self.cgpa >= 3.7:
            print("Grade A")

        elif self.cgpa >= 3.3:
            print("Grade B+")

        elif self.cgpa >= 3.0:
            print("Grade B")

        elif self.cgpa >= 2.5:
            print("Grade C")

        elif self.cgpa >= 2.0:
            print("Grade D")

        else:
            return "Fail"

    def Attendence(self):
        if self.attendance >= 75:
            return "Eligible"
        else:
            return "Not Eligible"
    
def login():
    attempts = 3
    username = "Admin"
    Password = "Admin123"

    while (attempts > 0):
        user = input("Enter Username: ")
        pswd = input("Enter Password: ")

        if (user == username and pswd == Password):
            print("\nLogin Successful!\n")
            return True
        else:
            attempts -= 1
            print(f"\nInvalid Username or Password!")
            print(f"Attempts Left: {attempts}")

    print("\nToo Many Attempt")
    return False
            

def Add_Student():
    pass

def View_Student():
    pass

def Search_Student():
    pass

def Update_Student():
    pass

def Delete_Student():
    pass

def Calculate_Grade():
    pass

def Attendence():
    pass

def Save_Data():
    pass

def Load_Data():
    pass

def Statistics():
    pass

def menu():
    while(True):

        print(" =================================")
        print("|   Student Management System     |")
        print(" =================================\n")

        print("1. Add Student")
        print("2. View Student")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Grade")
        print("7. Attendence")
        print("8. Save Data")
        print("9. Load Data")
        print("10. Statistics")
        print("11 Exit")


        choice = int(input("\nEnter Your Choice: "))

        match choice:
            case 1:
                Add_Student()

            case 2:
                View_Student()

            case 3:
                Search_Student()

            case 4:
                Update_Student()

            case 5:
                Delete_Student()

            case 6:
                Calculate_Grade()

            case 7:
                Attendence()

            case 8:
                Save_Data()

            case 9:
                Load_Data()

            case 10:
                Statistics()

            case 11:
                print("Thanks For Using Us")
                break

            case _:
                print("Invalid Input")

if login():
    menu()
else:
    print("Access Denied!")