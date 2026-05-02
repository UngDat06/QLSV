import csv
import json
import os

from models import create_student_from_dict


class StudentManager:
    def __init__(self):
        self.data_file = "students.json"
        self.students = []
        self.load_students()

    def load_students(self):
        if not os.path.exists(self.data_file):
            self.students = []
            return

        file = open(self.data_file, "r", encoding="utf-8")
        data = json.load(file)
        file.close()

        self.students = []
        for item in data:
            student = create_student_from_dict(item)
            self.students.append(student)

    def save_students(self):
        data = []
        for student in self.students:
            data.append(student.to_dict())

        file = open(self.data_file, "w", encoding="utf-8")
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.close()

    def add_student(self, student):
        old_student = self.find_by_id(student.student_id)
        if old_student is not None:
            print("Ma sinh vien da ton tai.")
            return

        self.students.append(student)
        self.save_students()
        print("Da them sinh vien.")

    def update_student(self, student_id, new_student):
        index = self.find_index_by_id(student_id)
        if index == -1:
            print("Khong tim thay sinh vien.")
            return

        old_student = self.find_by_id(new_student.student_id)
        if old_student is not None and old_student.student_id != student_id:
            print("Ma sinh vien moi da ton tai.")
            return

        self.students[index] = new_student
        self.save_students()
        print("Da cap nhat sinh vien.")

    def delete_student(self, student_id):
        index = self.find_index_by_id(student_id)
        if index == -1:
            print("Khong tim thay sinh vien.")
            return

        self.students.pop(index)
        self.save_students()
        print("Da xoa sinh vien.")

    def find_by_id(self, student_id):
        student_id = student_id.strip().lower()

        for student in self.students:
            if student.student_id.lower() == student_id:
                return student

        return None

    def find_index_by_id(self, student_id):
        student_id = student_id.strip().lower()

        for i in range(len(self.students)):
            if self.students[i].student_id.lower() == student_id:
                return i

        return -1

    def search_students(self, keyword):
        keyword = keyword.strip().lower()
        result = []

        for student in self.students:
            rank = student.get_academic_rank().lower()

            if (
                keyword in student.student_id.lower()
                or keyword in student.full_name.lower()
                or keyword in student.class_name.lower()
                or keyword in student.email.lower()
                or keyword in rank
            ):
                result.append(student)

        return result

    def show_statistics(self):
        total = len(self.students)
        excellent = 0
        good = 0
        average = 0
        weak = 0
        total_gpa = 0

        for student in self.students:
            gpa = student.get_gpa()
            rank = student.get_academic_rank()

            total_gpa = total_gpa + gpa

            if rank == "Xuat sac":
                excellent = excellent + 1
            elif rank == "Kha":
                good = good + 1
            elif rank == "Trung binh":
                average = average + 1
            else:
                weak = weak + 1

        if total > 0:
            average_gpa = round(total_gpa / total, 2)
        else:
            average_gpa = 0

        print("\nBAO CAO THONG KE")
        print("Tong sinh vien:", total)
        print("GPA trung binh:", average_gpa)
        print("Xuat sac:", excellent)
        print("Kha:", good)
        print("Trung binh:", average)
        print("Yeu:", weak)

    def export_csv(self):
        file = open("student_report.csv", "w", encoding="utf-8-sig", newline="")
        writer = csv.writer(file)

        writer.writerow([
            "Ma SV",
            "Ho ten",
            "Lop",
            "Email",
            "Diem Toan",
            "Diem Lap trinh",
            "Diem Tieng Anh",
            "GPA",
            "Hoc luc",
        ])

        for student in self.students:
            writer.writerow([
                student.student_id,
                student.full_name,
                student.class_name,
                student.email,
                student.math_score,
                student.programming_score,
                student.english_score,
                student.get_gpa(),
                student.get_academic_rank(),
            ])

        file.close()
        print("Da xuat bao cao: student_report.csv")
