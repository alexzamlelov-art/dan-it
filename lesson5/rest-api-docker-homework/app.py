import csv
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

# Файл с данными студентов
CSV_FILE = os.getenv("CSV_FILE", "students.csv")

# Поля студента
FIELDS = ["id", "first_name", "last_name", "age"]


# Чтение студентов из CSV
def read_students():
    if not os.path.exists(CSV_FILE):
        write_students([])

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        students = list(reader)

    return students


# Запись студентов в CSV
def write_students(students):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


# Поиск студента по ID
def find_student_by_id(students, student_id):
    for student in students:
        if int(student["id"]) == student_id:
            return student

    return None


# Проверка имени и фамилии
def validate_name(value):
    return isinstance(value, str) and value.strip() != ""


# Проверка возраста
def validate_age(value):
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


# Главная страница
@app.route("/")
def home():
    return "Students REST API is running!"


# GET: Получить всех студентов
@app.route("/students", methods=["GET"])
def get_students():
    students = read_students()

    return jsonify(students), 200


# GET: Получить студента по ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student_by_id(student_id):
    students = read_students()

    student = find_student_by_id(students, student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student), 200


# GET: Получить студентов по фамилии
@app.route("/students/lastname/<string:last_name>", methods=["GET"])
def get_students_by_lastname(last_name):
    students = read_students()

    result = []

    for student in students:
        if student["last_name"].lower() == last_name.lower():
            result.append(student)

    if not result:
        return jsonify({"error": "Students with this last name not found"}), 404

    return jsonify(result), 200


# POST: Добавить нового студента
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    required_fields = {"first_name", "last_name", "age"}

    if set(data.keys()) != required_fields:
        return jsonify({
            "error": "Required fields: first_name, last_name, age"
        }), 400

    if not validate_name(data["first_name"]):
        return jsonify({"error": "Invalid first_name"}), 400

    if not validate_name(data["last_name"]):
        return jsonify({"error": "Invalid last_name"}), 400

    if not validate_age(data["age"]):
        return jsonify({"error": "Age must be a positive integer"}), 400

    students = read_students()

    if students:
        new_id = max(int(student["id"]) for student in students) + 1
    else:
        new_id = 1

    new_student = {
        "id": str(new_id),
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "age": str(data["age"])
    }

    students.append(new_student)

    write_students(students)

    return jsonify(new_student), 201


# PUT: Полностью обновить данные студента
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    required_fields = {"first_name", "last_name", "age"}

    if set(data.keys()) != required_fields:
        return jsonify({
            "error": "Required fields: first_name, last_name, age"
        }), 400

    if not validate_name(data["first_name"]):
        return jsonify({"error": "Invalid first_name"}), 400

    if not validate_name(data["last_name"]):
        return jsonify({"error": "Invalid last_name"}), 400

    if not validate_age(data["age"]):
        return jsonify({"error": "Age must be a positive integer"}), 400

    students = read_students()

    student = find_student_by_id(students, student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    student["first_name"] = data["first_name"].strip()
    student["last_name"] = data["last_name"].strip()
    student["age"] = str(data["age"])

    write_students(students)

    return jsonify(student), 200


# PATCH: Изменить только возраст студента
@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_student_age(student_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    if set(data.keys()) != {"age"}:
        return jsonify({"error": "Required field: age"}), 400

    if not validate_age(data["age"]):
        return jsonify({"error": "Age must be a positive integer"}), 400

    students = read_students()

    student = find_student_by_id(students, student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    student["age"] = str(data["age"])

    write_students(students)

    return jsonify(student), 200


# DELETE: Удалить студента по ID
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = read_students()

    student = find_student_by_id(students, student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    students.remove(student)

    write_students(students)

    return jsonify({
        "message": "Student deleted successfully",
        "id": student_id
    }), 200


# Запуск сервера
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
