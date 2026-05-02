from models import Student
from student_manager import StudentManager


def input_required(label):
    while True:
        value = input(label).strip()
        if value != "":
            return value
        print("Gia tri khong duoc de trong.")


def input_score(label):
    while True:
        try:
            score = float(input(label))
            if score >= 0 and score <= 10:
                return score
            else:
                print("Diem phai tu 0 den 10.")
        except ValueError:
            print("Diem phai la so.")


def input_student():
    student_id = input_required("Ma sinh vien: ")
    full_name = input_required("Ho va ten: ")
    class_name = input_required("Lop: ")
    email = input("Email: ").strip()
    math_score = input_score("Diem Toan: ")
    programming_score = input_score("Diem Lap trinh: ")
    english_score = input_score("Diem Tieng Anh: ")

    student = Student(
        student_id,
        full_name,
        class_name,
        email,
        math_score,
        programming_score,
        english_score,
    )
    return student


def print_students(students):
    if len(students) == 0:
        print("Khong co sinh vien.")
        return

    print("-" * 112)
    print("%-12s%-24s%-12s%-24s%-8s%-12s" % ("Ma SV", "Ho ten", "Lop", "Email", "GPA", "Hoc luc"))
    print("-" * 112)

    for student in students:
        print(
            "%-12s%-24s%-12s%-24s%-8.2f%-12s"
            % (
                student.student_id,
                student.full_name,
                student.class_name,
                student.email,
                student.get_gpa(),
                student.get_academic_rank(),
            )
        )

    print("-" * 112)


def add_student(manager):
    student = input_student()
    manager.add_student(student)


def update_student(manager):
    student_id = input_required("Nhap ma sinh vien can sua: ")

    student = manager.find_by_id(student_id)
    if student is None:
        print("Khong tim thay sinh vien.")
        return

    print("Nhap thong tin moi:")
    new_student = input_student()
    manager.update_student(student_id, new_student)


def delete_student(manager):
    student_id = input_required("Nhap ma sinh vien can xoa: ")

    student = manager.find_by_id(student_id)
    if student is None:
        print("Khong tim thay sinh vien.")
        return

    confirm = input("Ban co chac muon xoa sinh vien nay? (y/n): ").strip().lower()
    if confirm == "y":
        manager.delete_student(student_id)
    else:
        print("Da huy xoa.")


def search_students(manager):
    keyword = input("Nhap tu khoa tim kiem: ")
    result = manager.search_students(keyword)
    print_students(result)


def show_menu():
    print("\n===== QUAN LY SINH VIEN =====")
    print("1. Them sinh vien")
    print("2. Sua sinh vien")
    print("3. Xoa sinh vien")
    print("4. Hien thi danh sach")
    print("5. Tim kiem sinh vien")
    print("6. Xem bao cao")
    print("7. Xuat bao cao CSV")
    print("0. Thoat")


def main():
    manager = StudentManager()

    while True:
        show_menu()
        choice = input("Chon chuc nang: ").strip()

        if choice == "1":
            add_student(manager)
        elif choice == "2":
            update_student(manager)
        elif choice == "3":
            delete_student(manager)
        elif choice == "4":
            print_students(manager.students)
        elif choice == "5":
            search_students(manager)
        elif choice == "6":
            manager.show_statistics()
        elif choice == "7":
            manager.export_csv()
        elif choice == "0":
            print("Tam biet.")
            break
        else:
            print("Lua chon khong hop le.")


main()
