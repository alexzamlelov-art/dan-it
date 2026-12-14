import requests

from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

# Файл для записи результатов
RESULTS_FILE = "results.txt"


# Вывод результата в консоль и запись в файл
def log_result(message):
    print(message)

    with open(RESULTS_FILE, "a", encoding="utf-8") as file:
        file.write(message + "\n")


# Выполнение HTTP-запроса и вывод результата
def send_request(method, url, data=None):
    try:
        response = requests.request(
            method=method,
            url=url,
            json=data
        )

        log_result(f"\n{method} {url}")
        log_result(f"Status Code: {response.status_code}")
        log_result(f"Response: {response.text}")

        return response

    except requests.exceptions.RequestException as error:
        log_result(f"\nRequest failed: {error}")
        return None


# Начало тестирования
with open(RESULTS_FILE, "w", encoding="utf-8") as file:
    file.write("REST API Students Test Results\n")
    file.write(f"Test started: {datetime.now()}\n")
    file.write("=" * 50 + "\n")


# 1. Получить всех студентов (GET)
send_request("GET", f"{BASE_URL}/students")


# 2. Создать трёх студентов (POST)
student_1 = {
    "first_name": "Alex",
    "last_name": "Ivanov",
    "age": 20
}

student_2 = {
    "first_name": "Maria",
    "last_name": "Petrova",
    "age": 22
}

student_3 = {
    "first_name": "Dmitry",
    "last_name": "Sidorov",
    "age": 25
}

response_1 = send_request(
    "POST",
    f"{BASE_URL}/students",
    student_1
)

response_2 = send_request(
    "POST",
    f"{BASE_URL}/students",
    student_2
)

response_3 = send_request(
    "POST",
    f"{BASE_URL}/students",
    student_3
)


# Получаем ID созданных студентов из ответов API
if response_1 and response_1.status_code == 201:
    id_1 = response_1.json()["id"]
else:
    id_1 = None

if response_2 and response_2.status_code == 201:
    id_2 = response_2.json()["id"]
else:
    id_2 = None

if response_3 and response_3.status_code == 201:
    id_3 = response_3.json()["id"]
else:
    id_3 = None


# 3. Получить всех студентов после создания (GET)
send_request("GET", f"{BASE_URL}/students")


# 4. Обновить возраст второго студента (PATCH)
if id_2 is not None:
    send_request(
        "PATCH",
        f"{BASE_URL}/students/{id_2}",
        {"age": 30}
    )


# 5. Получить информацию о втором студенте (GET)
if id_2 is not None:
    send_request(
        "GET",
        f"{BASE_URL}/students/{id_2}"
    )


# 6. Обновить имя, фамилию и возраст третьего студента (PUT)
if id_3 is not None:
    send_request(
        "PUT",
        f"{BASE_URL}/students/{id_3}",
        {
            "first_name": "Dmytro",
            "last_name": "Kovalenko",
            "age": 28
        }
    )


# 7. Получить информацию о третьем студенте (GET)
if id_3 is not None:
    send_request(
        "GET",
        f"{BASE_URL}/students/{id_3}"
    )


# 8. Получить всех студентов (GET)
send_request("GET", f"{BASE_URL}/students")


# 9. Удалить первого студента (DELETE)
if id_1 is not None:
    send_request(
        "DELETE",
        f"{BASE_URL}/students/{id_1}"
    )


# 10. Получить всех студентов после удаления (GET)
send_request("GET", f"{BASE_URL}/students")


log_result("\nTesting completed.")
