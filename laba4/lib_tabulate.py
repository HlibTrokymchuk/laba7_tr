from tabulate import tabulate

def demo_tabulate():
    print(tabulate([["Python", "Мова"], ["requests", "HTTP"]], headers=["Назва", "Опис"], tablefmt="grid"))
