import json

def demo_json():
    student = {"name": "Гліб", "group": "21-Кб"}
    encoded = json.dumps(student, ensure_ascii=False)
    print(encoded)
    print(json.loads(encoded))
