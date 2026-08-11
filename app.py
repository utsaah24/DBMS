import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password= ,  # Your DB password
        database=          # Your DB name
    )

# Function to insert student data into the database
def insert_student():
    print("\nEnter Student Details:")
    admno = int(input("Admission No: "))
    name = input("Name: ")
    rollnum = input("Roll Number: ")
    dob = input("Date of Birth (YYYY-MM-DD): ")
    address = input("Address: ")
    blood_group = input("Blood Group: ")
    emailid = input("Email ID: ")
    phone = input("Phone: ")
    class_ = input("Class: ")
    gender = input("Gender: ")

    db = connect_db()
    cursor = db.cursor()
    query = """
        INSERT INTO student (admno, name, rollnum, dob, address, blood_group, emailid, phone, class, gender)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    data = (admno, name, rollnum, dob, address, blood_group, emailid, phone, class_, gender)
    cursor.execute(query, data)
    db.commit()
    db.close()
    print("Student added successfully.\n")

# Choose test table
def choose_table():
    while True:
        print("""
Select Examination
1. Periodic Tests
2. Summative Tests""")
        choice = input("Enter Option: ")
        if choice == '1':
            return "marks_pt"
        elif choice == '2':
            return "marks_final"
        else:
            print("Invalid choice! Try again.")

# Insert marks
def insert_marks():
    table = choose_table()
    admno = int(input("Admission No: "))
    phy = int(input("Physics: "))
    chem = int(input("Chemistry: "))
    maths = int(input("Maths: "))
    eng = int(input("English: "))
    cs = int(input("CS: "))
    percent = round((phy + chem + maths + eng + cs) / 5, 2)

    db = connect_db()
    cursor = db.cursor()
    query = f"""
        INSERT INTO {table} (admno, physics, chemistry, maths, english, cs, percentage)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    data = (admno, phy, chem, maths, eng, cs, percent)
    cursor.execute(query, data)
    db.commit()
    db.close()
    print(f"Marks added to {table}.")

# Update marks
def update_marks():
    table = choose_table()
    admno = int(input("Admission No: "))
    print("Enter New Marks:")
    phy = int(input("Physics: "))
    chem = int(input("Chemistry: "))
    maths = int(input("Maths: "))
    eng = int(input("English: "))
    cs = int(input("CS: "))
    percent = round((phy + chem + maths + eng + cs) / 5, 2)

    db = connect_db()
    cursor = db.cursor()
    query = f"""
        UPDATE {table}
        SET physics=%s, chemistry=%s, maths=%s, english=%s, cs=%s, percentage=%s
        WHERE admno=%s
    """
    data = (phy, chem, maths, eng, cs, percent, admno)
    cursor.execute(query, data)
    db.commit()
    db.close()
    print(f"Marks updated in {table}.")

# Delete marks
def delete_marks():
    table = choose_table()
    admno = int(input("Admission No: "))

    db = connect_db()
    cursor = db.cursor()
    query = f"DELETE FROM {table} WHERE admno=%s"
    cursor.execute(query, (admno,))
    db.commit()
    db.close()
    print(f"Marks deleted from {table}.")

# View summary
def view_summary():
    db = connect_db()
    cursor = db.cursor()
    query = """
    SELECT s.name,
           COALESCE(pt.percentage, 0) AS pt_percent,
           COALESCE(f.percentage, 0) AS final_percent,
           ROUND(COALESCE(pt.percentage, 0)*0.3 + COALESCE(f.percentage, 0)*0.7, 2) AS combined_percent
    FROM student s
    LEFT JOIN marks_pt pt ON s.admno = pt.admno
    LEFT JOIN marks_final f ON s.admno = f.admno
    """
    cursor.execute(query)
    results = cursor.fetchall()

    print("\n--- Student Performance Summary ---")
    for row in results:
        print(f"Name: {row[0]} | PT%: {row[1]} | Final%: {row[2]} | Combined%: {row[3]}")
    db.close()

# Add attendance
def add_attendance():
    admno = int(input("Admission No: "))
    total_days = int(input("Total Working Days: "))
    present_days = int(input("Days Present: "))
    percent = round((present_days / total_days) * 100, 2)

    db = connect_db()
    cursor = db.cursor()
    query = """
        INSERT INTO attendance (admno, total_days, present_days, attendance_percent)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE total_days=%s, present_days=%s, attendance_percent=%s
    """
    data = (admno, total_days, present_days, percent, total_days, present_days, percent)
    cursor.execute(query, data)
    db.commit()
    db.close()
    print("Attendance recorded successfully.")

# View attendance
def view_attendance():
    db = connect_db()
    cursor = db.cursor()
    query = """
    SELECT s.name, a.total_days, a.present_days, a.attendance_percent
    FROM student s
    LEFT JOIN attendance a ON s.admno = a.admno
    """
    cursor.execute(query)
    results = cursor.fetchall()

    print("\n--- Attendance Report ---")
    for row in results:
        print(f"Name: {row[0]} | Total Days: {row[1]} | Present: {row[2]} | Attendance%: {row[3]}")
    db.close()
def generate_report_card():
    db = connect_db()
    cursor = db.cursor()
    query = """
        SELECT s.name, COALESCE(pt.percentage, 0) AS pt_percent, COALESCE(f.percentage, 0) AS final_percent, ROUND(COALESCE(pt.percentage, 0)*0.3 + COALESCE(f.percentage, 0)*0.7, 2) AS combined_percent
        FROM student s
        LEFT JOIN marks_pt pt ON s.admno = pt.admno
        LEFT JOIN marks_final f ON s.admno = f.admno
    """
    cursor.execute(query)
    results = cursor.fetchall()
    with open('report_card.txt', 'w') as f:
        for row in results:
            f.write(f"Name: {row[0]} | PT%: {row[1]} | Final%: {row[2]} | Combined%: {row[3]}\n")
    db.close()

# Add remarks
def add_remarks():
    admno = int(input("Admission No: "))
    mid_remark = input("Midterm Remark: ")
    final_remark = input("Final Remark: ")

    db = connect_db()
    cursor = db.cursor()
    query = """
        INSERT INTO remarks (admno, midterm_remark, final_remark)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE midterm_remark=%s, final_remark=%s
    """
    data = (admno, mid_remark, final_remark, mid_remark, final_remark)
    cursor.execute(query, data)
    db.commit()
    db.close()
    print("Remarks added/updated successfully.")

def filter_by_percentage():

    min_percent = float(input("Enter minimum combined percentage to filter: "))

    db = connect_db()
    cursor = db.cursor()

    query = """
        SELECT s.name,
               COALESCE(pt.percentage, 0) AS pt_percent,
               COALESCE(f.percentage, 0) AS final_percent,
               ROUND(COALESCE(pt.percentage, 0)*0.3 + COALESCE(f.percentage, 0)*0.7, 2) AS combined_percent
        FROM student s
        LEFT JOIN marks_pt pt ON s.admno = pt.admno
        LEFT JOIN marks_final f ON s.admno = f.admno
        HAVING combined_percent >= %s
    """

    cursor.execute(query, (min_percent,))
    results = cursor.fetchall()

    print("\n--- Students with Combined % >=", min_percent, "---")
    for row in results:
        print(f"Name: {row[0]} | PT%: {row[1]} | Final%: {row[2]} | Combined%: {row[3]}")
    
    db.close()


# View remarks
def view_remarks():
    db = connect_db()
    cursor = db.cursor()
    query = """
    SELECT s.name, r.midterm_remark, r.final_remark
    FROM student s
    LEFT JOIN remarks r ON s.admno = r.admno
    """
    cursor.execute(query)
    results = cursor.fetchall()

    print("\n--- Student Remarks ---")
    for row in results:
        print(f"Name: {row[0]} | Midterm Remark: {row[1]} | Final Remark: {row[2]}")
    db.close()

#Fees Management 
def manage_fee():
    db = connect_db()
    cursor = db.cursor()

    while True:
        print("\n--- Fee Management ---")
        print("1. Add Fee Record")
        print("2. Update Fee Record")
        print("3. View Fee Status")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            admno = int(input("Admission Number: "))
            term = input("Term (e.g., Term 1, Term 2): ")
            amount_paid = float(input("Amount Paid: "))
            amount_due = float(input("Amount Due: "))
            payment_date = input("Payment Date (YYYY-MM-DD): ")

            query = """
                INSERT INTO fee_status (admno, term, amount_paid, amount_due, payment_date)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(query, (admno, term, amount_paid, amount_due, payment_date))
            db.commit()
            print("Fee record added successfully.")

        elif choice == '2':
            fee_id = int(input("Fee ID to update: "))
            amount_paid = float(input("New Amount Paid: "))
            amount_due = float(input("New Amount Due: "))
            payment_date = input("New Payment Date (YYYY-MM-DD): ")

            query = """
                UPDATE fee_status
                SET amount_paid = %s, amount_due = %s, payment_date = %s
                WHERE fee_id = %s
            """
            cursor.execute(query, (amount_paid, amount_due, payment_date, fee_id))
            db.commit()
            print("Fee record updated.")

        elif choice == '3':
            cursor.execute("""
                SELECT fs.fee_id, s.name, fs.term, fs.amount_paid, fs.amount_due, fs.payment_date
                FROM fee_status fs
                JOIN student s ON fs.admno = s.admno
                ORDER BY fs.payment_date DESC
            """)
            results = cursor.fetchall()
            print("\n--- Fee Status Report ---")
            for row in results:
                print(f"Fee ID: {row[0]} | Name: {row[1]} | Term: {row[2]} | Paid: {row[3]} | Due: {row[4]} | Date: {row[5]}")

        elif choice == '4':
            break
        else:
            print("Invalid choice, try again.")

    db.close()





def main_menu():
    while True:
        print("""
===== Student Management System =====
1. Add Student
2. Add Marks
3. Update Marks
4. Delete Marks
5. View Summary
6. Add/Update Attendance
7. View Attendance
8. Filter by Combined %
9. Add/Update Remarks
10. View Remarks
11. Fees Management
12. Exit""")
        choice = input("Enter choice: ")

        if choice == '1':
            insert_student()
        elif choice == '2':
            insert_marks()
        elif choice == '3':
            update_marks()
        elif choice == '4':
            delete_marks()
        elif choice == '5':
            view_summary()
        elif choice == '6':
            add_attendance()
        elif choice == '7':
            view_attendance()
        elif choice == '8':
            filter_by_percentage()
        elif choice == '9':
            add_remarks()
        elif choice == '10':
            view_remarks()
        elif choice=='11':
            manage_fees()
        elif choice == '12':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main_menu()



