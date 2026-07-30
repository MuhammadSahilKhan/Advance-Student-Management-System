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
            return "Grade A"

        elif self.cgpa >= 3.3:
            return "Grade B+"

        elif self.cgpa >= 3.0:
            return "Grade B"

        elif self.cgpa >= 2.5:
            return "Grade C"

        elif self.cgpa >= 2.0:
            return "Grade D"

        else:
            return "Fail"

    def Attendence(self):
        if self.attendance >= 75:
            return "Eligible"
        else:
            return "Not Eligible"

    def Update_Student(self, name, father_name, age, semester, cgpa, attendance, location):
        self.name = name
        self.father_name = father_name
        self.age = age
        self.semester = semester
        self.cgpa = cgpa
        self.attendance = attendance
        self.location = location

    def to_dict(self):

        return {
            "Name": self.name,
            "Father Name": self.father_name,
            "Age": self.age,
            "Roll No": self.roll_no,
            "Semester": self.semester,
            "CGPA": self.cgpa,
            "Attendance": self.attendance,
            "Location": self.location
        }

    def __str__(self):

        return (
            f"\nRoll Number : {self.roll_no}"
            f"\nName        : {self.name}"
            f"\nFather Name : {self.father_name}"
            f"\nAge         : {self.age}"
            f"\nSemester    : {self.semester}"
            f"\nCGPA        : {self.cgpa}"
            f"\nAttendance  : {self.attendance}%"
            f"\nLocation    : {self.location}"
            f"\nGrade       : {self.Calculate_Grade()}"
            f"\nStatus      : {self.Attendence()}"
        )

    
    
class StudentManagementSystem:
    def __init__(self):
        self.students = {}
        self.username = "Admin"
        self.password = "Admin123"

    def login(self):
        attempts = 3
        
        while (attempts > 0):
            user = input("Enter Username: ")
            pswd = input("Enter Password: ")
    
            if (user == self.username and pswd == self.password):
                print("\nLogin Successful!\n")
                return True
            else:
                attempts -= 1
                print(f"\nInvalid Username or Password!")
                print(f"Attempts Left: {attempts}")
    
        print("\nToo Many Attempt")
        return False

    def menu(self):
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

            try:
                choice = int(input("\nEnter Your Choice: "))

                match choice:
                    case 1:
                        self.Add_Student()

                    case 2:
                        self.View_Student()

                    case 3:
                        self.Search_Student()

                    case 4:
                        self.Update_Student()

                    case 5:
                        self.Delete_Student()

                    case 6:
                        self.Calculate_Grade()

                    case 7:
                        self.Attendence()

                    case 8:
                        self.Save_Data()

                    case 9:
                        self.Load_Data()

                    case 10:
                        self.Statistics()

                    case 11:
                        print("Thanks For Using Us")
                        break

                    case _:
                        print("Invalid Input")

            except ValueError:
                print("Please enter numbers only.")




    def run(self):

        if self.login():
            self.Load_Data()
            self.menu()
            self.Save_Data()
        else:
            print("Access Denied!")


    def Add_Student(self):
        print("\n========== Add Student ==========\n")

        roll_no = input("Enter Roll Number: ")

        if roll_no in self.students:
            print("Student with this Roll Number already exists!")
            return
        try:
            name = input("Enter Name: ")
            father_name = input("Enter Father Name: ")
            age = int(input("Enter Age: "))
            semester = input("Enter Semester: ")
            cgpa = float(input("Enter CGPA: "))
            attendance = float(input("Enter Attendance (%): "))
            location = input("Enter Location: ")

        except ValueError:
            print("Invalid Input!")
            return

        student = Student(
            name,
            father_name,
            age,
            roll_no,
            semester,
            cgpa,
            attendance,
            location
        )

        self.students[roll_no] = student

        print("\nStudent Added Successfully!")
        print(f"Total Students: {Student.total_students}")


        
    def View_Student(self):

        print("\n========== Student Records ==========\n")

        if len(self.students) == 0:
            print("No Student Record Found!")
            return

        for student in self.students.values():
            print(student)
            print("-" * 40)



    def Search_Student(self):

        roll_no = input("Enter Roll Number to Search: ")

        if roll_no in self.students:

            print("\nStudent Found\n")
            print(self.students[roll_no])

        else:
            print("Student Not Found!")



    def Update_Student(self):
        pass

    def Delete_Student(self):
        pass

    def Calculate_Grade(self):
        pass

    def Attendence(self):
        pass

    def Save_Data(self):
        pass

    def Load_Data(self):
        pass

    def Statistics(self):
        pass

def main():
    sms = StudentManagementSystem()
    sms.run()


if __name__ == "__main__":
    main()