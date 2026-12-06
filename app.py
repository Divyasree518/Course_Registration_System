from flask import Flask, render_template, request, redirect, url_for
from database import students
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        course = request.form.get("course")

        if not name or not email or not phone or not course:
            return "Please fill all fields."

        student = {
            "name": name,
            "email": email,
            "phone": phone,
            "course": course,
            "registration_date": datetime.now()
        }

        students.insert_one(student)

        return redirect(url_for("success"))

    return render_template("register.html")


@app.route("/success")
def success():
    return render_template("success.html")


@app.route("/admin")
def admin():
    all_students = list(students.find())

    return render_template(
        "admin.html",
        students=all_students
    )


@app.route("/delete/<student_id>", methods=["POST"])
def delete_student(student_id):
    from bson.objectid import ObjectId

    students.delete_one({
        "_id": ObjectId(student_id)
    })

    return redirect(url_for("admin"))


if __name__ == "__main__":
    app.run(debug=True)