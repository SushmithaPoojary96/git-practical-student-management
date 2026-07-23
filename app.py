from flask import Flask, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from db_config import get_database


app =Flask(__name__)
db =get_database()

app.route("/")
def index():
    students =db.students.find()
    return render_template("index.html",students=students)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        db.students.insert_one({
            "name": request.form["name"],
            "age": int(request.form["age"]),
            "course":request.form["course"]
    })
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route("/edit/<id>", methods=["GET", "POST"])
def edit_student(id):
    student = db.students.find_one({"_id": ObjectId(id)})
    if request.method == "POST":
        db.students.update_one({"_id": ObjectId(id)}, {
            "$set": {
                "name": request.form["name"],
                "age": int(request.form["age"]),
                "course": request.form["course"]
            }
        })
        return redirect(url_for("index"))
    return render_template("edit.html", student=student)

@app.route("/delete/<id>")
def delete_Student(id):
    db.students.delete_one({"id":ObjectId(id)})
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)