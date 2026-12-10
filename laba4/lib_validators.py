import validators

def demo_validators():
    print("Коректний URL:", bool(validators.url("https://example.com")))
