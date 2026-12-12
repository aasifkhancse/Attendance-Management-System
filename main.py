import csv
import os
from datetime import datetime

USER_FILE = "users.csv"
ATTENDANCE_FILE = "attendance.csv"

Create files if not available

def create_files():
if not os.path.exists(USER_FILE):
with open(USER_FILE, "w", newline="") as f:
writer = csv.writer(f)
writer.writerow(["ID", "Name", "Email"])

if not os.path.exists(ATTENDANCE_FILE):  
    with open(ATTENDANCE_FILE, "w", newline="") as f:  
        writer = csv.writer(f)  
        writer.writerow(["ID", "Name", "Date", "Status"])

Add User

def add_user():
user_id = input("Enter User ID: ")

with open(USER_FILE, "r") as f:  
    users = list(csv.DictReader(f))  

if any(user["ID"] == user_id for user in users):  
    print("User ID already exists!")  
    return  

name = input("Enter Name: ")  
email = input("Enter Email: ")  

with open(USER_FILE, "a", newline="") as f:  
    writer = csv.writer(f)  
    writer.writerow([user_id, name, email])  

print("User added successfully!")

View Users

def view_users():
with open(USER_FILE, "r") as f:
users = csv.DictReader(f)

print("\n--- USER LIST ---")  
    for user in users:  
        print(user)

Search User

def search_user():
user_id = input("Enter User ID: ")

with open(USER_FILE, "r") as f:  
    users = csv.DictReader(f)  

    for user in users:  
        if user["ID"] == user_id:  
            print("User Found:", user)  
            return  

print("User not found!")

Mark Attendance

def mark_attendance():
user_id = input("Enter User ID: ")

with open(USER_FILE, "r") as f:  
    users = list(csv.DictReader(f))  

user = next((u for u in users if u["ID"] == user_id), None)  

if user is None:  
    print("User not found!")  
    return  

status = input("Enter P for Present or A for Absent: ").upper()  

if status not in ["P", "A"]:  
    print("Invalid status!")  
    return  

date = datetime.now().strftime("%Y-%m-%d")  

with open(ATTENDANCE_FILE, "a", newline="") as f:  
    writer = csv.writer(f)  
    writer.writerow(  
        [user_id, user["Name"], date, "Present" if status == "P" else "Absent"]  
    )  

print("Attendance marked successfully!")

View Attendance

def view_attendance():
with open(ATTENDANCE_FILE, "r") as f:
records = csv.DictReader(f)

print("\n--- ATTENDANCE RECORDS ---")  
    for record in records:  
        print(record)

Delete User

def delete_user():
user_id = input("Enter User ID: ")

with open(USER_FILE, "r") as f:  
    users = list(csv.DictReader(f))  

updated_users = [user for user in users if user["ID"] != user_id]  

if len(users) == len(updated_users):  
    print("User not found!")  
    return  

with open(USER_FILE, "w", newline="") as f:  
    writer = csv.DictWriter(f, fieldnames=["ID", "Name", "Email"])  
    writer.writeheader()  
    writer.writerows(updated_users)  

print("User deleted successfully!")

Main Menu

def main():
create_files()

while True:  
    print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")  
    print("1. Add User")  
    print("2. View Users")  
    print("3. Search User")  
    print("4. Mark Attendance")  
    print("5. View Attendance")  
    print("6. Delete User")  
    print("7. Exit")  

    choice = input("Enter your choice: ")  

    if choice == "1":  
        add_user()  
    elif choice == "2":  
        view_users()  
    elif choice == "3":  
        search_user()  
    elif choice == "4":  
        mark_attendance()  
    elif choice == "5":  
        view_attendance()  
    elif choice == "6":  
        delete_user()  
    elif choice == "7":  
        print("Thank you!")  
        break  
    else:  
        print("Invalid choice!")

if name == "main":
main()

Write repo name and description
