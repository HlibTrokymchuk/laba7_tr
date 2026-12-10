from store import Store

def main():
    shop = Store()
    print("=== КОНСОЛЬНИЙ МІНІМАГАЗИН ===")
    role = input("1 — Покупець, 2 — Адміністратор: ").strip()

    if role == "2":
        login = input("Логін: ")
        password = input("Пароль: ")
        if login == "admin" and password == "admin123":
            shop.admin_menu()
        else:
            print("Невірний логін або пароль.")
    else:
        shop.customer_menu()

if __name__ == "__main__":
    main()
