# PHAN NGUOI 1 PHU TRACH:
# - Dinh nghia class Student
# - Luu thong tin co ban cua sinh vien
# - Tinh GPA tu diem 3 mon
# - Xep loai hoc luc theo GPA
# - Chuyen du lieu sinh vien sang dictionary de luu file
class Student:
    def __init__(self, student_id, full_name, class_name, email, math_score, programming_score, english_score):
        self.student_id = student_id
        self.full_name = full_name
        self.class_name = class_name
        self.email = email
        self.math_score = math_score
        self.programming_score = programming_score
        self.english_score = english_score

    def get_gpa(self):
        total = self.math_score + self.programming_score + self.english_score
        return round(total / 3, 2)

    def get_academic_rank(self):
        gpa = self.get_gpa()

        if gpa >= 8.5:
            return "Xuat sac"
        elif gpa >= 7.0:
            return "Kha"
        elif gpa >= 5.0:
            return "Trung binh"
        else:
            return "Yeu"

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "full_name": self.full_name,
            "class_name": self.class_name,
            "email": self.email,
            "math_score": self.math_score,
            "programming_score": self.programming_score,
            "english_score": self.english_score,
        }


def create_student_from_dict(data):
    return Student(
        data["student_id"],
        data["full_name"],
        data["class_name"],
        data.get("email", ""),
        float(data["math_score"]),
        float(data["programming_score"]),
        float(data["english_score"]),
    )
