from lib_requests import demo_requests
from lib_colorama import demo_colorama
from lib_tabulate import demo_tabulate
from lib_qrcode import demo_qrcode
from lib_pillow import demo_pillow
from lib_slugify import demo_slugify
from lib_validators import demo_validators
from lib_pyfiglet import demo_pyfiglet
from lib_emoji import demo_emoji
from lib_faker import demo_faker
from std_datetime import demo_datetime
from std_random import demo_random
from std_math import demo_math
from std_json import demo_json
from std_pathlib import demo_pathlib

def main():
    demos = [
        demo_requests, demo_colorama, demo_tabulate, demo_qrcode, demo_pillow,
        demo_slugify, demo_validators, demo_pyfiglet, demo_emoji, demo_faker,
        demo_datetime, demo_random, demo_math, demo_json, demo_pathlib
    ]
    print("ЛАБОРАТОРНА РОБОТА №4 — Бібліотеки Python")
    for index, demo in enumerate(demos, 1):
        print(f"\\n[{index}/15] {demo.__name__}")
        try:
            demo()
        except Exception as error:
            print("Помилка демонстрації:", error)

if __name__ == "__main__":
    main()
