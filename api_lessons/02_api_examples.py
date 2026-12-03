# =====================================================================
# LESSON 2: A REAL API WITH FLASK
# =====================================================================
# Flask is a Python library for building APIs and websites.
# If you ever need to install it:  pip install flask
#
# Run this file:   python api_lessons/02_api_examples.py
# Stop it:         press CTRL + C in the terminal
#
# Keep it RUNNING while you test with Postman.

from flask import Flask, jsonify, request

# Flask   -> creates our app (the server)
# jsonify -> turns Python data into a JSON response
# request -> holds what the client sent to us

app = Flask(__name__)

# Our "database" is just a list.
# It RESETS every time the server restarts.
students = [
    {"id": 1, "name": "Amina", "age": 25, "course": "IT"},
    {"id": 2, "name": "Brian", "age": 22, "course": "Business"},
]
next_id = 3   # the id the next new student will get


# A helper function: find one student by id.
def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None   # nobody has that id


# A helper function: read the JSON body the client sent.
# It gives back None if the body is missing or is not a JSON object.
def read_body():
    data = request.get_json(silent=True)
    if isinstance(data, dict):
        return data
    return None


# ---------------------------------------------------------------------
# HOW A ROUTE WORKS
# ---------------------------------------------------------------------
# @app.route("/path", methods=["GET"]) means:
# "When a GET request arrives at /path, run the function below."
#
# return jsonify(data), 200
#                ^       ^
#             the body   the status code


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to my first API"}), 200


# ----- GET: all students ---------------------------------------------
# Also supports a QUERY PARAMETER for filtering:  /students?course=IT
@app.route("/students", methods=["GET"])
def get_students():
    course = request.args.get("course")   # None if not given
    if course:
        matches = [s for s in students if s["course"] == course]
        return jsonify(matches), 200
    return jsonify(students), 200


# ----- GET: one student ----------------------------------------------
# <int:student_id> is a PATH PARAMETER. In /students/2 it is 2.
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student), 200


# ----- POST: create a student ----------------------------------------
@app.route("/students", methods=["POST"])
def create_student():
    global next_id   # we want to change the variable defined above

    data = read_body()
    # Never trust what the client sends. Check it first!
    if data is None or not all(key in data for key in ["name", "age", "course"]):
        return jsonify({"error": "name, age and course are required"}), 400

    student = {
        "id": next_id,        # the SERVER chooses the id
        "name": data["name"],
        "age": data["age"],
        "course": data["course"],
    }
    students.append(student)
    next_id += 1
    return jsonify(student), 201   # 201 = Created


# ----- PUT: replace a whole student ----------------------------------
@app.route("/students/<int:student_id>", methods=["PUT"])
def replace_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404

    data = read_body()
    if data is None or not all(key in data for key in ["name", "age", "course"]):
        return jsonify({"error": "PUT needs name, age and course"}), 400

    student["name"] = data["name"]
    student["age"] = data["age"]
    student["course"] = data["course"]
    return jsonify(student), 200


# ----- PATCH: change part of a student -------------------------------
@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404

    data = read_body()
    if data is None:
        return jsonify({"error": "Send a JSON object"}), 400

    # Only change the fields that were sent.
    for key in ["name", "age", "course"]:
        if key in data:
            student[key] = data[key]
    return jsonify(student), 200


# ----- DELETE: remove a student --------------------------------------
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    student = find_student(student_id)
    if student is None:
        return jsonify({"error": "Student not found"}), 404

    students.remove(student)
    return jsonify({"message": "Student deleted"}), 200


# Start the server only when we run this file directly.
# debug=True restarts the server when you save changes and shows
# detailed errors. Use it for LEARNING only, never on a live website.
if __name__ == "__main__":
    app.run(debug=True, port=5000)

# NEXT: keep this running and open 03_postman_testing.md
