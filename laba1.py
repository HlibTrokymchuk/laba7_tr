# Лабораторна робота №1
# Тема: Змінні, типи даних та оператори Python

print("Hello, world!")
print("-" * 45)

# 1. Створення змінних різних типів даних
number_int = 25
number_float = 3.14
number_complex = 2 + 3j
text = "Python"
is_student = True
nothing = None

my_list = [1, 2, 3, 4]
my_tuple = (10, 20, 30)
my_set = {1, 2, 3, 3}  
my_dict = {"ім'я": "Олександр", "вік": 18}


variables = {
    "Ціле число": number_int,
    "Дійсне число": number_float,
    "Комплексне число": number_complex,
    "Рядок": text,
    "Логічне значення": is_student,
    "None": nothing,
    "Список": my_list,
    "Кортеж": my_tuple,
    "Множина": my_set,
    "Словник": my_dict,
}

print("\nЗначення змінних та їх типи:")
for name, value in variables.items():
    print(f"{name}: {value!r}; тип: {type(value).__name__}")


a = 15
b = 4
print("\nАрифметичні оператори:")
print("Додавання:", a + b)
print("Віднімання:", a - b)
print("Множення:", a * b)
print("Ділення:", a / b)
print("Цілочисельне ділення:", a // b)
print("Остача від ділення:", a % b)
print("Піднесення до степеня:", a ** b)

print("\nОператори порівняння:")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

print("\nЛогічні оператори:")
print("and:", a > 10 and b < 10)
print("or:", a < 10 or b < 10)
print("not:", not (a == b))

print("\nОператори присвоєння:")
x = 10
x += 5
print("Після x += 5:", x)
x -= 2
print("Після x -= 2:", x)
x *= 2
print("Після x *= 2:", x)
x /= 2
print("Після x /= 2:", x)
x //= 2
print("Після x //= 2:", x)
x %= 3
print("Після x %= 3:", x)
x **= 2
print("Після x **= 2:", x)

print("\nОператори належності та ідентичності:")
print("'Py' in text:", "Py" in text)
print("'Java' not in text:", "Java" not in text)
print("number_int is number_float:", number_int is number_float)
print("number_int is not number_float:", number_int is not number_float)

print("\nПобітові оператори:")
m = 6 
n = 3
print("m & n:", m & n)
print("m | n:", m | n)
print("m ^ n:", m ^ n)
print("~m:", ~m)
print("m << 1:", m << 1)
print("m >> 1:", m >> 1)

age = 18
status = "Повнолітній" if age >= 18 else "Неповнолітній"
print("\nУмовний вираз:", status)

print("\nКінець лабораторної роботи №1.")
