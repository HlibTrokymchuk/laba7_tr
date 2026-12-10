from functools import wraps

def log_success(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("Функція завершила роботу без помилок")
        return result
    return wrapper
