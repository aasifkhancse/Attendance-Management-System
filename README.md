📋 Attendance Management System

A simple and efficient Attendance Management System developed using Python. This project uses CSV file handling to manage user information and daily attendance records. It provides basic CRUD operations (Create, Read, Delete) and attendance tracking through a menu-driven console interface.

---

🚀 Features

- Add User: Register new users with ID, name, and email.
- View Users: Display all registered users.
- Search User: Find a user using their unique ID.
- Mark Attendance: Record daily attendance as Present or Absent.
- View Attendance: Display all attendance records.
- Delete User: Remove user information from the system.
- Automatic File Creation: Create CSV files automatically if they do not exist.
- Permanent Data Storage: Store user and attendance records in CSV files.

🛠️ Technologies Used
```
Technology| Purpose
Python 3| Core programming language
CSV Module| Read and write CSV files
OS Module| Check file existence
Datetime Module| Generate current date
File Handling| Store and retrieve data
```
📁 Project Structure
```
Attendance-Management-System/
│
├── main.py
├── users.csv
├── attendance.csv
├── README.md
└── LICENSE
```
File Description:
```
- "main.py" – Main application containing all functions and menu operations.
- "users.csv" – Stores user information (ID, Name, Email).
- "attendance.csv" – Stores attendance records (ID, Name, Date, Status).
- "README.md" – Project documentation.
- "LICENSE" – MIT License.
```
⚙️ Installation & Setup

1. Clone the Repository
```
git clone https://github.com/aasifkhancse/Attendance-Management-System.git
```
2. Navigate to Project Directory
```
cd Attendance-Management-System
```
3. Run the Application
```
python main.py
```

No external Python packages are required. All modules used in this project are included in Python's standard library.

💻 Application Menu
```
===== ATTENDANCE MANAGEMENT SYSTEM =====

1. Add User
2. View Users
3. Search User
4. Mark Attendance
5. View Attendance
6. Delete User
7. Exit

Enter your choice:
```
📊 Sample Data
```
Users (users.csv)

ID| Name| Email
101| Aasif| aasif@gmail.com
102| Rahul| rahul@gmail.com

Attendance (attendance.csv)

ID| Name| Date| Status
101| Aasif| 2026-12-12| Present
102| Rahul| 2026-12-12| Absent
```
📚 Python Concepts Practiced

This project demonstrates practical implementation of:

- Functions and conditional statements
- Loops and user input
- Lists and dictionaries
- CSV file handling
- Reading and writing files
- Exception-free file existence checks
- Date and time management
- CRUD operations
- Modular programming

🔮 Future Improvements

The following features can be added in future versions:

- User Login and Authentication
- Admin and User Roles
- Update User Information
- Prevent Duplicate Daily Attendance
- Attendance Percentage Calculation
- Monthly Attendance Reports
- Export Attendance Reports to Excel
- Database Integration (MySQL / SQLite)
- Graphical User Interface (GUI)

🎯 Project Purpose

This project was developed to practice Python programming, file handling, CSV operations, and basic management system development.

It is suitable for Python beginners who want to build practical projects and improve their programming skills.

👨‍💻 Author

Aasif Khan

- GitHub:
```
 https://github.com/aasifkhancse
```
- Repository:
  ```
  https://github.com/aasifkhancse/Attendance-Management-System
  ```

📄 License

This project is licensed under the MIT License. See the "LICENSE" MIT file for details.

---

⭐ If you find this project useful, consider giving it a star on GitHub!

Thank you for visiting this repository!
