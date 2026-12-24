"""Лабораторная работа № 11. Git workflow: класс и функции для CI."""
class Streamer:
    def __init__(self, nickname, subscribers):
        self.nickname = nickname
        self.subscribers = subscribers
        self.donates = []

    def add_donate(self, amount):
        if amount < 0:
            raise ValueError("Донат должен быть неотрицательным")
        self.donates.append(amount)

    def total_donates(self):
        return sum(self.donates)

    def average_donate(self):
        return self.total_donates() / len(self.donates) if self.donates else 0


def print_stats(streamer):
    print(f"Стример: {streamer.nickname}")
    print(f"Подписчики: {streamer.subscribers}")
    print(f"Всего донатов: {streamer.total_donates()}")
    print(f"Средний донат: {streamer.average_donate():.2f}")


def main():
    streamer = Streamer("exonaz", 1200)
    for donation in (500, 150, 350):
        streamer.add_donate(donation)
    print_stats(streamer)

if __name__ == "__main__":
    main()
