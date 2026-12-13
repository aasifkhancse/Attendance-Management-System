
# 📋 Attendance Management System | Python Console Application

A simple and efficient Attendance Management System developed using Python. This project uses CSV file handling to manage user information and daily attendance records. It provides basic CRUD operations (Create, Read, Delete) and attendance tracking through a menu-driven console interface.

---

## 📌 About the Project

The Attendance Management System is a Python-based application designed to simplify user management and daily attendance tracking.

It allows users to register new users, view registered users, search users by their unique ID, mark attendance as Present or Absent, view attendance records, and delete user information.

The application uses CSV files for permanent data storage, allowing user information and attendance records to remain available between program executions.

This project demonstrates practical implementation of Python functions, file handling, CSV operations, conditional statements, loops, and date and time management.

---

## 🚀 Features

### 👤 User Management
- ➕ Add new users with ID, name, and email.
- 📋 View all registered users.
- 🔍 Search users using their unique ID.
- 🗑️ Delete user information.

### 📅 Attendance Management
- ✅ Mark attendance as Present.
- ❌ Mark attendance as Absent.
- 📊 View all attendance records.
- 📆 Automatically generate the current attendance date.
- 📝 Maintain daily attendance records.

### 📁 File Management
- 📄 Automatically create CSV files if they do not exist.
- 💾 Store user information permanently.
- 💾 Store attendance records permanently.
- 📖 Read and write CSV files.
- 🔄 Retrieve previously stored records.

### 💻 Application Management
- 🔁 Menu-driven console interface.
- ⚙️ Simple user input handling.
- 📌 Basic CRUD operations.
- 🛡️ File existence checking.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| CSV Module | Reading and writing CSV files |
| OS Module | Checking file existence |
| Datetime Module | Generating current date |
| File Handling | Storing and retrieving data |
| Functions | Organizing application operations |
| Conditional Statements | Decision-making and validation |
| Loops | Repeated menu interactions |
| Lists and Dictionaries | Managing application data |

---

## 📚 Python Libraries Used

```python
import csv
import os
from datetime import datetime
```

### Library Description

- `csv` – Reads and writes user and attendance records.
- `os` – Checks whether CSV files exist.
- `datetime` – Generates the current date for attendance records.

**Note:** No external Python packages are required. All modules used in this project are included in Python's standard library.

---

## 📂 Project Structure

```text
Attendance-Management-System/
│
├── main.py
├── users.csv
├── attendance.csv
├── README.md
└── LICENSE
```

### 📄 File Description

| File | Description |
|---|---|
| `main.py` | Main application containing all functions and menu operations |
| `users.csv` | Stores user information (ID, Name, Email) |
| `attendance.csv` | Stores attendance records (ID, Name, Date, Status) |
| `README.md` | Project documentation |
| `LICENSE` | MIT License information |

**Note:** CSV files may be created automatically when the application runs if they do not already exist.

---

## ⚙️ Installation and Setup

### 📋 Prerequisites

Make sure the following software is installed:

- Python 3.
- Python IDLE, VS Code, or PyCharm.
- Git (optional).

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aasifkhancse/Attendance-Management-System.git
```

### 2️⃣ Navigate to Project Directory

```bash
cd Attendance-Management-System
```

### 3️⃣ Run the Application

```bash
python main.py
```

**For Windows users**, you can also use:

```bash
py main.py
```

### 📦 Required Packages

No external packages are required.

The application uses Python's built-in standard library modules.

---

## 💻 Application Menu

The application provides an interactive menu to manage users and attendance records.

```text
========================================
      📋 ATTENDANCE MANAGEMENT SYSTEM
========================================

1. Add User
2. View Users
3. Search User
4. Mark Attendance
5. View Attendance
6. Delete User
7. Exit

========================================
Enter Your Choice:
```

---

## 🔄 Application Workflow

```text
              Start Application
                      |
                      v
                  Main Menu
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Add User    View Users   Search User
          |           |           |
          v           v           v
       Enter       Display      Enter User
       Details     Records         ID
          |           |           |
          v           v           v
      Save User    Complete     Find User
      in CSV                       |
                                   v
                              Display Result

                      |
                      v
               Mark Attendance
                      |
                      v
                Select User
                      |
                      v
              Enter Attendance
               Present/Absent
                      |
                      v
              Generate Current Date
                      |
                      v
             Save Attendance in CSV
                      |
                      v
               View Attendance
                      |
                      v
               Display Records
                      |
                      v
                 Delete User
                      |
                      v
               Update User File
                      |
                      v
                  Exit
```

---

## 📊 Sample Data

### 👤 Users (users.csv)

| ID | Name | Email |
|---|---|---|
| 101 | Aasif | aasif@gmail.com |
| 102 | Rahul | rahul@gmail.com |

### 📅 Attendance (attendance.csv)

| ID | Name | Date | Status |
|---|---|---|---|
| 101 | Aasif | 2026-12-12 | Present |
| 102 | Rahul | 2026-12-12 | Absent |

**Note:** The above records are sample data for demonstration purposes.

---

## 🧠 CRUD Operations

The project implements basic CRUD functionality.

| Operation | Functionality |
|---|---|
| Create | Add new user records |
| Read | View and search user records |
| Update | Not implemented in the current version |
| Delete | Remove user information |

---

## 📚 Python Concepts Practiced

This project demonstrates practical implementation of:

- Functions and conditional statements.
- Loops and user input.
- Lists and dictionaries.
- CSV file handling.
- Reading and writing files.
- File existence checks.
- Date and time management.
- CRUD operations.
- Modular programming.
- Menu-driven application development.
- Data storage and retrieval.

---

## 🎯 Learning Objectives

- Understand Python programming fundamentals.
- Learn how to work with CSV files.
- Practice file handling operations.
- Understand CRUD operations.
- Implement user management functionality.
- Learn how to manage daily attendance records.
- Work with Python's built-in modules.
- Develop real-world console-based applications.

---

## 🔮 Future Improvements

The following features can be added in future versions:

- 🔐 User Login and Authentication.
- 👨‍💼 Admin and User Roles.
- ✏️ Update User Information.
- 🚫 Prevent Duplicate Daily Attendance.
- 📊 Attendance Percentage Calculation.
- 📅 Monthly Attendance Reports.
- 📈 Export Attendance Reports to Excel.
- 🗄️ Database Integration (MySQL / SQLite).
- 🖥️ Graphical User Interface (GUI).
- 📧 Email Notifications.
- 📱 Mobile Application Integration.
- 📊 Dashboard for Attendance Analytics.

---

## 🎯 Project Purpose

This project was developed to practice Python programming, file handling, CSV operations, and basic management system development.

It is suitable for Python beginners who want to build practical projects and improve their programming skills.

---

## 👨‍💻 Author

**Aasif Khan**

- GitHub Profile: [@aasifkhancse](https://github.com/aasifkhancse)
- Project Repository: [Attendance Management System](https://github.com/aasifkhancse/Attendance-Management-System)

---

## 📄 License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star on GitHub.

Your support is appreciated!

**Thank you for visiting my repository!** 🚀
