import json
import csv
import os

# 1 задание
country = {
    "страна": "Франция",
    "столица": "Париж"
}

with open("country.json", "w", encoding="utf-8") as file:
    json.dump(country, file, indent=2, ensure_ascii=False)

print("country.json создан")


with open("country.json", "r", encoding="utf-8") as file:
    data = json.load(file)

data["язык"] = "французский"

with open("country.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2, ensure_ascii=False)

print("В country.json добавлен ключ 'язык'")



# 2 звдание
test_data = {
    "Имя": "Анна",
    "Возраст": 20,
    "Город": "Москва"
}

with open("test_json", "w", encoding="utf-8") as file:
    json.dump(test_data, file, indent=2, ensure_ascii=False)

print("test_json создан")


with open("test_json", "r", encoding="utf-8") as file:
    data = json.load(file)

filename = "employees_with_salary.csv"

with open(filename, "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)

    if os.path.getsize(filename) == 0:
        writer.writerow(["Имя", "Возраст", "Город", "Должность", "Зарплата"])

    writer.writerow([
        data["Имя"],
        data["Возраст"],
        data["Город"],
        "Стажёр",
        50000
    ])

print("Данные добавлены в employees_with_salary.csv")