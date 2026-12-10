from faker import Faker

def demo_faker():
    fake = Faker("uk_UA")
    print("Ім'я:", fake.name())
    print("Місто:", fake.city())
