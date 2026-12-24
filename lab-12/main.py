"""Лабораторная работа № 12. Обработка исключений и работа с файлами."""
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent

def safe_division():
    try:
        a = int(input("Введите первое число: "))
        b = int(input("Введите второе число: "))
        print("Результат:", a / b)
    except ValueError:
        print("Введено не число!")
    except ZeroDivisionError:
        print("На ноль делить нельзя!")

def division_with_finally():
    try:
        x = int(input("Введите число для 10 / x: "))
        print("Результат:", 10 / x)
    except ValueError:
        print("Нужно ввести целое число")
    except ZeroDivisionError:
        print("Деление на ноль невозможно")
    finally:
        print("Программа завершена")

def file_demo():
    path = BASE / "hello.txt"
    with path.open("w", encoding="utf-8") as file:
        file.write("Привет\nКак дела?\nПока\n")
    with path.open("r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    print("Задание 3 — строки:", lines)
    print("Количество строк:", len(lines))
    with path.open("a", encoding="utf-8") as file:
        file.write("Ещё одна строка\n")
    print("Задание 4 — всё содержимое:")
    print(path.read_text(encoding="utf-8"), end="")

class Streamer:
    def __init__(self, nickname, subscribers, donates):
        self.nickname = nickname
        self.subscribers = int(subscribers)
        self.donates = [int(value) for value in donates]

    def to_line(self):
        return f"{self.nickname};{self.subscribers};{','.join(map(str, self.donates))}"

def streamer_from_line(line):
    nickname, subscribers_text, donates_text = line.strip().split(";")
    donates = [int(v) for v in donates_text.split(",") if v] if donates_text else []
    return Streamer(nickname, int(subscribers_text), donates)

def save_to_file(objects, filename):
    with Path(filename).open("w", encoding="utf-8") as file:
        for obj in objects:
            file.write(obj.to_line() + "\n")

def load_from_file(filename):
    objects = []
    try:
        with Path(filename).open("r", encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                if line.strip():
                    try:
                        objects.append(streamer_from_line(line))
                    except ValueError as error:
                        print(f"Ошибка в строке {number}: {error}")
    except FileNotFoundError:
        print("Файл не найден, начинаем с пустого списка.")
    return objects

def main():
    if sys.stdin.isatty():
        safe_division()
        division_with_finally()
    file_demo()
    streamers = [
        Streamer("GolubKin", 1200, [500, 150]),
        Streamer("FrostMiron", 850, [200, 300, 100]),
        Streamer("NightFox", 2400, [750, 250]),
    ]
    restored = streamer_from_line(streamers[0].to_line())
    assert restored.nickname == streamers[0].nickname
    assert restored.subscribers == streamers[0].subscribers
    assert restored.donates == streamers[0].donates
    data_path = BASE / "data.txt"
    save_to_file(streamers, data_path)
    for streamer in load_from_file(data_path):
        total = sum(streamer.donates)
        average = total / len(streamer.donates) if streamer.donates else 0
        print(f"Стример: {streamer.nickname}")
        print(f"Подписчики: {streamer.subscribers}")
        print(f"Всего донатов: {total}")
        print(f"Средний донат: {average}")

if __name__ == "__main__":
    main()
