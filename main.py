from utils import get_current_time, generate_random_number
from api import get_random_joke

def main():
    while True:
        print("\n1 - Показать текущее время")
        print("2 - Сгенерировать случайное число")
        print("3 - Получить шутку из интернета")
        print("0 - Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            print("Текущее время:", get_current_time())

        elif choice == "2":
            print("Случайное число:", generate_random_number())

        elif choice == "3":
            print("Шутка:", get_random_joke())

        elif choice == "0":
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор!")

if __name__ == "__main__":
    main()
    