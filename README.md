# 🎓 Student Management System

A **console-based Student Management System** built with **Python** using Object-Oriented Programming (OOP) principles.  
The system provides a complete solution for managing student records, including adding, updating, searching, deleting, grading, attendance tracking, statistics, and file-based data persistence.

This project was developed to practice and demonstrate real-world implementation of **Python OOP concepts, data structures, file handling, and software design principles**.

---

# 📌 Project Overview

The Student Management System allows an administrator to manage student information efficiently through a command-line interface.

The application provides:

- Admin authentication
- Student record management
- Academic performance evaluation
- Attendance monitoring
- Data storage using CSV files
- Statistical analysis of student records

---

# ✨ Features

## 🔐 Authentication System

- Admin login functionality
- Username and password verification
- Maximum login attempt limitation
- Access control before entering the system

---

## 👨‍🎓 Student Management

The system supports complete CRUD operations:

### ➕ Add Student
- Add new student records
- Store:
  - Name
  - Father Name
  - Age
  - Roll Number
  - Semester
  - CGPA
  - Attendance
  - Location

### 👀 View Students
- Display all registered students
- Show complete student details
- Automatically calculate grade and attendance status

### 🔍 Search Student
- Search student records using roll number

### ✏️ Update Student
- Modify existing student information

### 🗑️ Delete Student
- Remove student records from the system

---

# 📊 Academic Features

## Grade Calculation

The system automatically calculates grades based on CGPA:

| CGPA Range | Grade |
|------------|-------|
| 3.7+ | A |
| 3.3+ | B+ |
| 3.0+ | B |
| 2.5+ | C |
| 2.0+ | D |
| Below 2.0 | Fail |

---

## Attendance Management

The system checks attendance eligibility:

- Attendance ≥ 75% → Eligible
- Attendance < 75% → Not Eligible

---

## 📈 Statistics

The system provides:

- Total number of students
- Average CGPA
- Highest CGPA
- Lowest CGPA

---

# 💾 Data Storage

Student records are stored permanently using CSV file handling.

Features:

- Save records into CSV file
- Load previous records automatically
- Maintain data after program restart

Example:

```
students.csv
```

---

# 🏗️ Project Architecture

```
Student Management System
│
├── Student Class
│   │
│   ├── Student Attributes
│   ├── Grade Calculation
│   ├── Attendance Checking
│   ├── Data Conversion
│   └── String Representation
│
│
└── StudentManagementSystem Class
    │
    ├── Authentication
    ├── Menu Handling
    ├── Student Operations
    ├── File Management
    └── Statistics
```

---

# 🧠 Object-Oriented Programming Concepts Used

## Classes and Objects

Implemented two main classes:

```python
class Student:
class StudentManagementSystem:
```

Objects are created from these classes to manage data and functionality.

---

## Constructors

Used constructors to initialize object data:

```python
def __init__(self):
```

---

## Instance Variables

Student information is stored using object attributes:

```python
self.name
self.cgpa
self.attendance
self.roll_no
```

---

## Class Variables

Used to maintain total student count:

```python
Student.total_students
```

---

## Encapsulation

Data manipulation is controlled through class methods:

```python
Update_Student()
Calculate_Grade()
Attendence()
```

---

## Magic Methods

Implemented:

```python
__str__()
```

to customize student object display.

Example:

```python
print(student)
```

automatically displays complete student information.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming Language |
| OOP | Application Design |
| CSV | Data Storage |
| Dictionary | Record Management |
| Exception Handling | Error Management |

---

# 📂 Project Structure

```
Student-Management-System/
│
├── SMS.py
├── students.csv
├── README.md
└── requirements.txt
```

---

# ⚙️ Installation & Setup

## Clone Repository

```bash
git clone https://github.com/yourusername/Student-Management-System.git
```

## Open Project Folder

```bash
cd Student-Management-System
```

## Run Application

```bash
python SMS.py
```

---

# 🔑 Default Credentials

```
Username:
Admin

Password:
Admin123
```

---

# 🖥️ Application Menu

```
=================================
|   Student Management System    |
=================================

1. Add Student
2. View Student
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Grade
7. Attendance
8. Save Data
9. Load Data
10. Statistics
11. Exit
```

---

# 🎯 Learning Objectives

Through this project, the following concepts were implemented:

- Python fundamentals
- Functions and methods
- Object-Oriented Programming
- Classes and Objects
- Constructors
- Encapsulation
- Magic Methods
- File Handling
- CSV Processing
- Exception Handling
- Data Structures
- Real-world application design

---

# 🚀 Future Enhancements

Possible improvements:

- Add graphical user interface (GUI) using Tkinter/PyQt
- Integrate MySQL database
- Add multiple user roles:
  - Admin
  - Teacher
  - Student
- Add password encryption
- Generate PDF student reports
- Add email notification system
- Create web version using Flask/Django

---

# 👨‍💻 Author

**Muhammad Sahil Khan**

BS Artificial Intelligence Student  
Institute of Space Technology (IST)

---

# ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub.
