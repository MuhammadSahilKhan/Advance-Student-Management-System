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

            print("")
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

        roll_no = input("Enter Roll Number to Update: ")

        if roll_no not in self.students:
            print("Student Not Found!")
            return

        student = self.students[roll_no]

        print("\nEnter New Details\n")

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

        student.Update_Student(
            name,
            father_name,
            age,
            semester,
            cgpa,
            attendance,
            location
        )

        print("\nStudent Updated Successfully!")


    def Delete_Student(self):

        print("\n========== Delete Student ==========\n")

        roll_no = input("Enter Roll Number to Delete: ")

        if roll_no in self.students:

            del self.students[roll_no]

            Student.total_students -= 1

            print("\nStudent Deleted Successfully!")

        else:
            print("\nStudent Not Found!")

        
    def Calculate_Grade(self):

        roll_no = input("Enter Roll Number: ")

        if roll_no in self.students:

            student = self.students[roll_no]

            print(f"Grade: {student.Calculate_Grade()}")

        else:
            print("Student Not Found!")


    def Attendence(self):

        roll_no = input("Enter Roll Number: ")

        if roll_no in self.students:

            student = self.students[roll_no]

            print(f"Attendance: {student.attendance}%")
            print(f"Status: {student.Attendence()}")

        else:
            print("Student Not Found!")


    def Save_Data(self):

        filename = "students.csv"

        with open(filename, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "Name",
                    "Father Name",
                    "Age",
                    "Roll No",
                    "Semester",
                    "CGPA",
                    "Attendance",
                    "Location"
                ]
            )

            writer.writeheader()

            for student in self.students.values():

                writer.writerow(student.to_dict())


        print("\nData Saved Successfully!")


    def Load_Data(self):

        filename = "students.csv"

        self.students.clear()
        Student.total_students = 0

        try:
            with open(filename, "r") as file:
                reader = csv.DictReader(file)

                for row in reader:

                    student = Student(
                        row["Name"],
                        row["Father Name"],
                        int(row["Age"]),
                        row["Roll No"],
                        row["Semester"],
                        float(row["CGPA"]),
                        float(row["Attendance"]),
                        row["Location"]
                    )

                    self.students[row["Roll No"]] = student

            print("\nData Loaded Successfully!")

        except FileNotFoundError:
            print("\nNo Previous Data Found!")


    def Statistics(self):

        print("\n========== Statistics ==========\n")


        if len(self.students) == 0:

            print("No Student Record Available!")
            return


        total = len(self.students)


        total_cgpa = 0

        highest = 0

        lowest = 4


        for student in self.students.values():

            total_cgpa += student.cgpa


            if student.cgpa > highest:
                highest = student.cgpa


            if student.cgpa < lowest:
                lowest = student.cgpa



        average = total_cgpa / total


        print(f"Total Students : {total}")
        print(f"Average CGPA   : {average:.2f}")
        print(f"Highest CGPA   : {highest}")
        print(f"Lowest CGPA    : {lowest}")



def main():
    sms = StudentManagementSystem()
    sms.run()


if __name__ == "__main__":
    main()