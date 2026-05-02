import logging

from flask import Flask, redirect, render_template, request, send_file

from models import Student
from student_manager import StudentManager


app = Flask(__name__)

logging.basicConfig(
    filename="flask_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

manager = StudentManager()


def get_score(value):
    try:
        score = float(value)
        if score < 0 or score > 10:
            return None
        return score
    except ValueError:
        return None


@app.route("/")
def index():
    keyword = request.args.get("keyword", "")
    students = manager.search_students(keyword)
    stats = manager.get_statistics()

    return render_template(
        "index.html",
        students=students,
        stats=stats,
        keyword=keyword,
        edit_student=None,
        message="",
    )


@app.route("/add", methods=["POST"])
def add_student():
    math_score = get_score(request.form["math_score"])
    programming_score = get_score(request.form["programming_score"])
    english_score = get_score(request.form["english_score"])

    if math_score is None or programming_score is None or english_score is None:
        logging.warning("Them sinh vien that bai vi diem khong hop le.")
        return redirect("/")

    student = Student(
        request.form["student_id"].strip(),
        request.form["full_name"].strip(),
        request.form["class_name"].strip(),
        request.form["email"].strip(),
        math_score,
        programming_score,
        english_score,
    )

    manager.add_student(student)
    return redirect("/")


@app.route("/edit/<student_id>")
def edit_student(student_id):
    student = manager.find_by_id(student_id)
    stats = manager.get_statistics()

    return render_template(
        "index.html",
        students=manager.students,
        stats=stats,
        keyword="",
        edit_student=student,
        message="",
    )


@app.route("/update/<old_student_id>", methods=["POST"])
def update_student(old_student_id):
    math_score = get_score(request.form["math_score"])
    programming_score = get_score(request.form["programming_score"])
    english_score = get_score(request.form["english_score"])

    if math_score is None or programming_score is None or english_score is None:
        logging.warning("Cap nhat sinh vien that bai vi diem khong hop le.")
        return redirect("/")

    student = Student(
        request.form["student_id"].strip(),
        request.form["full_name"].strip(),
        request.form["class_name"].strip(),
        request.form["email"].strip(),
        math_score,
        programming_score,
        english_score,
    )

    manager.update_student(old_student_id, student)
    return redirect("/")


@app.route("/delete/<student_id>", methods=["POST"])
def delete_student(student_id):
    manager.delete_student(student_id)
    return redirect("/")


@app.route("/export")
def export_report():
    file_path = manager.export_csv()
    return send_file(file_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
