import csv
import json
import logging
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
            logging.info("Chua co file students.json.")
            return

        try:
            file = open(self.data_file, "r", encoding="utf-8")
            data = json.load(file)
            file.close()
        except json.JSONDecodeError:
            self.students = []
            logging.error("File students.json bi loi.")
            return

        self.students = []
        for item in data:
            student = create_student_from_dict(item)
            self.students.append(student)

        logging.info("Da doc du lieu sinh vien.")

    def save_students(self):
        data = []
        for student in self.students:
            data.append(student.to_dict())

        file = open(self.data_file, "w", encoding="utf-8")
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.close()

        logging.info("Da luu du lieu sinh vien.")

    def add_student(self, student):
        if student.student_id == "" or student.full_name == "" or student.class_name == "":
            logging.warning("Them that bai vi thieu thong tin.")
            return

        old_student = self.find_by_id(student.student_id)
        if old_student is not None:
            logging.warning("Them that bai vi trung ma sinh vien: %s.", student.student_id)
            return

        self.students.append(student)
        self.save_students()
        logging.info("Da them sinh vien: %s.", student.student_id)

    def update_student(self, old_student_id, new_student):
        index = self.find_index_by_id(old_student_id)
        if index == -1:
            logging.warning("Sua that bai vi khong tim thay sinh vien: %s.", old_student_id)
            return

        duplicated_student = self.find_by_id(new_student.student_id)
        if duplicated_student is not None and duplicated_student.student_id != old_student_id:
            logging.warning("Sua that bai vi trung ma moi: %s.", new_student.student_id)
            return

        self.students[index] = new_student
        self.save_students()
        logging.info("Da sua sinh vien: %s.", old_student_id)

    def delete_student(self, student_id):
        index = self.find_index_by_id(student_id)
        if index == -1:
            logging.warning("Xoa that bai vi khong tim thay sinh vien: %s.", student_id)
            return

        self.students.pop(index)
        self.save_students()
        logging.info("Da xoa sinh vien: %s.", student_id)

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

        if keyword == "":
            return self.students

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

        logging.info("Tim kiem sinh vien voi tu khoa: %s.", keyword)
        return result

    def get_statistics(self):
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

        return {
            "total": total,
            "average_gpa": average_gpa,
            "excellent": excellent,
            "good": good,
            "average": average,
            "weak": weak,
        }

    def export_csv(self):
        file_path = "student_report.csv"
        file = open(file_path, "w", encoding="utf-8-sig", newline="")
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
        logging.info("Da xuat bao cao CSV.")
        return file_path
