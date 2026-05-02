import logging

from models import Student
from student_manager import StudentManager


logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def input_required(label):
    while True:
        value = input(label).strip()
        if value != "":
            return value
        print("Gia tri khong duoc de trong.")
        logging.warning("Nguoi dung nhap thieu du lieu bat buoc.")


def input_score(label):
    while True:
        try:
            score = float(input(label))
            if score >= 0 and score <= 10:
                return score
            else:
                print("Diem phai tu 0 den 10.")
                logging.warning("Nguoi dung nhap diem ngoai khoang 0-10: %s.", score)
        except ValueError:
            print("Diem phai la so.")
            logging.warning("Nguoi dung nhap diem khong phai so.")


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
    logging.info("Nguoi dung chon chuc nang them sinh vien.")
    student = input_student()
    manager.add_student(student)


def update_student(manager):
    logging.info("Nguoi dung chon chuc nang sua sinh vien.")
    student_id = input_required("Nhap ma sinh vien can sua: ")

    student = manager.find_by_id(student_id)
    if student is None:
        print("Khong tim thay sinh vien.")
        return

    print("Nhap thong tin moi:")
    new_student = input_student()
    manager.update_student(student_id, new_student)


def delete_student(manager):
    logging.info("Nguoi dung chon chuc nang xoa sinh vien.")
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
        logging.info("Nguoi dung huy xoa sinh vien: %s.", student_id)


def search_students(manager):
    logging.info("Nguoi dung chon chuc nang tim kiem sinh vien.")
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
    logging.info("Bat dau chuong trinh quan ly sinh vien.")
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
            logging.info("Ket thuc chuong trinh.")
            break
        else:
            print("Lua chon khong hop le.")
            logging.warning("Nguoi dung chon sai menu: %s.", choice)


main()
