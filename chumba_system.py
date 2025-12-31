import sqlite3

def connect_db():
    """Establishes connection and creates the table if it doesn't exist."""
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            grade TEXT
        )
    ''')
    conn.commit()
    return conn

def add_student(name, age, grade):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    conn.commit()
    print(f"Student '{name}' added successfully!")
    conn.close()

def view_students():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    print("\n--- Student Records ---")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Grade: {row[3]}")
    conn.close()

def update_student(student_id, new_grade):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET grade = ? WHERE id = ?", (new_grade, student_id))
    conn.commit()
    if cursor.rowcount > 0:
        print(f"Student ID {student_id} updated.")
    else:
        print("Student not found.")
    conn.close()

def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    print(f"Student ID {student_id} deleted.")
    conn.close()

# --- Main Interface ---
def main():
    connect_db() # Initialize DB
    while True:
        print("\n1. Add Student  2. View Students  3. Update Grade  4. Delete Student  5. Exit")
        choice = input("Select an option: ")
        
        if choice == '1':
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            grade = input("Enter Grade: ")
            add_student(name, age, grade)
        elif choice == '2':
            view_students()
        elif choice == '3':
            sid = int(input("Enter Student ID to update: "))
            new_g = input("Enter New Grade: ")
            update_student(sid, new_g)
        elif choice == '4':
            sid = int(input("Enter Student ID to delete: "))
            delete_student(sid)
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
