import requests

def demo_requests():
    request = requests.Request("GET", "https://example.com", params={"student": "Hlib"})
    print("Підготовлений URL:", request.prepare().url)
