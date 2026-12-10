from pathlib import Path

def demo_pathlib():
    print("Поточна папка:", Path.cwd())
    print("Файл main.py існує:", (Path(__file__).parent / "main.py").exists())
