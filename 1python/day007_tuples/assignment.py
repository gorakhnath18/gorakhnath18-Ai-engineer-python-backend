# Student Management System

# A student record is stored as a tuple:
# (student_id, name, marks)
students = [
    (101, "Aarav", 85),
    (102, "Riya", 92),
    (103, "Kabir", 76),
]


def display_students():
    """Display all student records."""
    print("\nStudent Records")

    # If the list is empty, there are no records to display.
    if not students:
        print("No students found.")
        return

    # Loop through every tuple in the students list.
    for student_id, name, marks in students:
        print(f"ID: {student_id}, Name: {name}, Marks: {marks}")


def add_student(student_id, name, marks):
    """Add a new student record."""
    # Check whether the student ID already exists.
    for existing_id, _, _ in students:
        if existing_id == student_id:
            print(f"Student ID {student_id} already exists.")
            return

    # Append a tuple containing the new student details.
    students.append((student_id, name, marks))
    print(f"Student {name} added successfully.")


def remove_student(student_id):
    """Remove a student by student ID."""
    # Enumerate gives both the index and the tuple at that index.
    for index, (existing_id, name, _) in enumerate(students):
        if existing_id == student_id:
            # Remove the tuple at the matching index.
            students.pop(index)
            print(f"Student {name} removed successfully.")
            return

    print(f"Student ID {student_id} not found.")


def search_student(student_id):
    """Search for a student by student ID."""
    for existing_id, name, marks in students:
        if existing_id == student_id:
            print(f"Found: ID {existing_id}, Name {name}, Marks {marks}")
            return

    print(f"Student ID {student_id} not found.")


def sort_students_by_marks():
    """Sort students from highest marks to lowest marks."""
    # key=lambda student: student[2] selects the marks field from each tuple.
    sorted_students = sorted(students, key=lambda student: student[2], reverse=True)

    print("\nStudents Sorted by Marks (Highest to Lowest)")
    for student_id, name, marks in sorted_students:
        print(f"ID: {student_id}, Name: {name}, Marks: {marks}")


def find_highest_and_lowest_marks():
    """Find the students with the highest and lowest marks."""
    if not students:
        print("No students available.")
        return

    # max() and min() use the third tuple item as the marks value.
    highest = max(students, key=lambda student: student[2])
    lowest = min(students, key=lambda student: student[2])

    print(f"Highest marks: {highest[1]} - {highest[2]}")
    print(f"Lowest marks: {lowest[1]} - {lowest[2]}")


# Demonstration of every system operation
display_students()

add_student(104, "Meera", 88)
add_student(101, "Duplicate", 50)

search_student(102)
search_student(999)

sort_students_by_marks()
find_highest_and_lowest_marks()

remove_student(103)
remove_student(999)

display_students()