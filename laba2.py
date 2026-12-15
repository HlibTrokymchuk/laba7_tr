
users = {
    "student1": {
        "password": "pass123",
        "name": "Олександр",
        "grades": [12, 10, 8, 11, 4, 9, 3, 7]
    },
    "student2": {
        "password": "qwerty",
        "name": "Марія",
        "grades": [9, 5, 6, 12, 10, 4, 2]
    },
    "student3": {
        "password": "python",
        "name": "Андрій",
        "grades": [4, 3, 8, 7, 11, 12, 6, 1]
    },
    "student4": {
        "password": "12345",
        "name": "Ірина",
        "grades": [10, 10, 9, 5, 4, 2, 12]
    }
}

print("=" * 50)
print("        СИСТЕМА ПЕРЕГЛЯДУ ОЦІНОК")
print("=" * 50)

login = input("Введіть логін: ").strip()
password = input("Введіть пароль: ").strip()

if login in users and users[login]["password"] == password:
    user = users[login]
    grades = user["grades"]

    print("\nАвторизація успішна!")
    print(f"Вітаємо, {user['name']}!")
    print("\nВаші оцінки:")

    if grades:
        for index, grade in enumerate(grades, start=1):
            print(f"{index}. {grade}")
    else:
        print("Оцінок поки немає.")

  
    satisfactory = sum(1 for grade in grades if 5 <= grade <= 12)
    unsatisfactory = sum(1 for grade in grades if 1 <= grade <= 4)

    print("\nСтатистика оцінок:")
    print(f"Задовільних оцінок (від 5 до 12): {satisfactory}")
    print(f"Незадовільних оцінок (від 1 до 4): {unsatisfactory}")
    print(f"Усього оцінок: {len(grades)}")
else:
    print("\nПомилка: неправильний логін або пароль.")
    print("Доступ до оцінок заборонено.")

print("\nЗавершення роботи програми.")
