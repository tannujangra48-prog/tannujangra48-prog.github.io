<<<<<<< HEAD
"""In-memory student record manager for Python practice."""


def main():
    students = {}
    while True:
        print("\n1. Add/update  2. List  3. Find  4. Delete  5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Name: ").strip()
            if not student_id or not name:
                print("ID and name are required.")
                continue
            try:
                score = float(input("Score (0-100): "))
                if not 0 <= score <= 100:
                    raise ValueError
            except ValueError:
                print("Enter a valid score between 0 and 100.")
                continue
            students[student_id] = {"name": name, "score": score}
            print("Student saved.")
        elif choice == "2":
            if not students:
                print("No student records yet.")
            for student_id, student in students.items():
                print(f"{student_id}: {student['name']} - {student['score']:.1f}")
        elif choice == "3":
            student_id = input("Student ID: ").strip()
            student = students.get(student_id)
            print(student if student else "Student not found.")
        elif choice == "4":
            student_id = input("Student ID: ").strip()
            if students.pop(student_id, None) is None:
                print("Student not found.")
            else:
                print("Student deleted.")
        elif choice == "5":
            break
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
=======
"""In-memory student record manager for Python practice."""


def main():
    students = {}
    while True:
        print("\n1. Add/update  2. List  3. Find  4. Delete  5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Name: ").strip()
            if not student_id or not name:
                print("ID and name are required.")
                continue
            try:
                score = float(input("Score (0-100): "))
                if not 0 <= score <= 100:
                    raise ValueError
            except ValueError:
                print("Enter a valid score between 0 and 100.")
                continue
            students[student_id] = {"name": name, "score": score}
            print("Student saved.")
        elif choice == "2":
            if not students:
                print("No student records yet.")
            for student_id, student in students.items():
                print(f"{student_id}: {student['name']} - {student['score']:.1f}")
        elif choice == "3":
            student_id = input("Student ID: ").strip()
            student = students.get(student_id)
            print(student if student else "Student not found.")
        elif choice == "4":
            student_id = input("Student ID: ").strip()
            if students.pop(student_id, None) is None:
                print("Student not found.")
            else:
                print("Student deleted.")
        elif choice == "5":
            break
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
>>>>>>> origin/main
