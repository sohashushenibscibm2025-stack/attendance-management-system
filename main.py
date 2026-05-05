class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.present = 0
        self.total = 0

    def mark_attendance(self, status):
        self.total += 1
        if status:
            self.present += 1

    def percentage(self):
        if self.total == 0:
            return 0
        return (self.present / self.total) * 100


class AttendanceSystem:
    def __init__(self):
        self.students = {}

    def add_student(self):
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")

        if roll in self.students:
            print("⚠️ Student already exists!\n")
        else:
            self.students[roll] = Student(roll, name)
            print("✅ Student Added Successfully!\n")

    def mark_attendance(self):
        roll = input("Enter Roll No: ")

        if roll not in self.students:
            print("❌ Student not found!\n")
            return

        choice = input("Present (P) / Absent (A): ").lower()

        if choice == 'p':
            self.students[roll].mark_attendance(True)
            print("✔️ Marked Present\n")
        elif choice == 'a':
            self.students[roll].mark_attendance(False)
            print("✔️ Marked Absent\n")
        else:
            print("❌ Invalid choice!\n")

    def view_all(self):
        if not self.students:
            print("⚠️ No student records found!\n")
            return

        print("\n📊 Attendance Report")
        print("-" * 65)
        print(f"{'Roll No':<10}{'Name':<20}{'Present':<10}{'Total':<10}{'%':<10}")
        print("-" * 65)

        for s in self.students.values():
            print(f"{s.roll_no:<10}{s.name:<20}{s.present:<10}{s.total:<10}{s.percentage():.2f}")

        print("-" * 65)

    def shortage(self):
        print("\n⚠️ Students Below 75% Attendance")
        print("-" * 65)

        found = False
        for s in self.students.values():
            if s.total > 0 and s.percentage() < 75:
                print(f"{s.roll_no:<10}{s.name:<20}{s.percentage():.2f}%")
                found = True

        if not found:
            print("🎉 No students with shortage!")

        print("-" * 65)

    def search(self):
        roll = input("Enter Roll No: ")
        s = self.students.get(roll)

        if s:
            print("\n🔍 Student Found:")
            print(f"Roll No : {s.roll_no}")
            print(f"Name    : {s.name}")
            print(f"Present : {s.present}")
            print(f"Total   : {s.total}")
            print(f"%       : {s.percentage():.2f}\n")
        else:
            print("❌ Student not found!\n")


def main():
    system = AttendanceSystem()

    while True:
        print("\n===== 🎓 Smart Attendance System =====")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View All Records")
        print("4. Show Shortage (<75%)")
        print("5. Search Student")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            system.add_student()
        elif choice == '2':
            system.mark_attendance()
        elif choice == '3':
            system.view_all()
        elif choice == '4':
            system.shortage()
        elif choice == '5':
            system.search()
        elif choice == '6':
            print("👋 Exiting... Thank You!")
            break
        else:
            print("❌ Invalid choice!\n")


if __name__ == "__main__":
    main()