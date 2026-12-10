from colorama import init, Fore

def demo_colorama():
    init(autoreset=True)
    print(Fore.GREEN + "Colorama: кольоровий текст у консолі")
