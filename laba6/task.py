from decorator import log_success

@log_success
def calculate_sum(a, b):
    return a + b

if __name__ == "__main__":
    print("Результат:", calculate_sum(12, 8))
