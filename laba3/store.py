import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("inventory.json")

class Store:
    def __init__(self):
        self.products = self.load_products()
        self.cart = {}

    @staticmethod
    def load_products():
        if DATA_FILE.exists():
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        products = {
            "1": {"name": "Навушники", "price": 799.90, "stock": 12},
            "2": {"name": "Мишка", "price": 459.00, "stock": 20},
            "3": {"name": "Клавіатура", "price": 1099.50, "stock": 8},
            "4": {"name": "Флешка 64 ГБ", "price": 249.99, "stock": 30},
            "5": {"name": "Килимок", "price": 189.00, "stock": 15},
        }
        Store.save_products(products)
        return products

    @staticmethod
    def save_products(products):
        DATA_FILE.write_text(
            json.dumps(products, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

    def show_catalog(self):
        print("\\n--- КАТАЛОГ ---")
        for pid, item in sorted(self.products.items(), key=lambda pair: pair[1]["price"]):
            print(f'{pid}. {item["name"]} — {item["price"]:.2f} грн (залишок: {item["stock"]})')

    def show_cart(self):
        if not self.cart:
            print("Кошик порожній.")
            return
        total = 0
        print("\\n--- КОШИК ---")
        for pid, quantity in self.cart.items():
            item = self.products[pid]
            subtotal = item["price"] * quantity
            total += subtotal
            print(f'{item["name"]} × {quantity} = {subtotal:.2f} грн')
        print(f"Разом: {total:.2f} грн")

    def add_to_cart(self):
        self.show_catalog()
        pid = input("ID товару: ").strip()
        if pid not in self.products:
            print("Такого товару немає.")
            return
        try:
            quantity = int(input("Кількість: "))
        except ValueError:
            print("Кількість має бути числом.")
            return
        available = self.products[pid]["stock"] - self.cart.get(pid, 0)
        if quantity < 1 or quantity > available:
            print("Некоректна кількість або недостатньо товару.")
            return
        self.cart[pid] = self.cart.get(pid, 0) + quantity
        print("Товар додано до кошика.")

    def remove_from_cart(self):
        self.show_cart()
        pid = input("ID товару для видалення: ").strip()
        if pid in self.cart:
            del self.cart[pid]
            print("Товар видалено.")
        else:
            print("Такого товару немає в кошику.")

    def checkout(self):
        if not self.cart:
            print("Кошик порожній.")
            return
        total = sum(self.products[pid]["price"] * qty for pid, qty in self.cart.items())
        for pid, qty in self.cart.items():
            self.products[pid]["stock"] -= qty
        self.save_products(self.products)
        self.cart.clear()
        print(f"Покупку оформлено. До сплати: {total:.2f} грн")

    def customer_menu(self):
        actions = {
            "1": self.show_catalog,
            "2": self.add_to_cart,
            "3": self.remove_from_cart,
            "4": self.show_cart,
            "5": self.checkout,
        }
        while True:
            print("\\n1. Каталог\\n2. Додати в кошик\\n3. Видалити з кошика"
                  "\\n4. Переглянути кошик\\n5. Купити\\n0. Вихід")
            choice = input("Ваш вибір: ").strip()
            if choice == "0":
                break
            actions.get(choice, lambda: print("Невідома команда."))()

    def admin_menu(self):
        while True:
            print("\\n--- АДМІНІСТРАТОР ---\\n1. Переглянути залишки\\n2. Каталог\\n0. Вихід")
            choice = input("Ваш вибір: ").strip()
            if choice == "0":
                break
            elif choice == "1":
                for item in self.products.values():
                    print(f'{item["name"]}: {item["stock"]} шт.')
            elif choice == "2":
                self.show_catalog()
            else:
                print("Невідома команда.")
