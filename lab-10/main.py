"""Лабораторная работа №10. Класс Стример и функции для работы с ним."""

class Streamer:
    """Хранит статистику стримера."""
    def __init__(self, nick, followers):
        self.nick = nick
        self.followers = followers
        self.donates = []

    def add_donate(self, amount):
        if amount < 0:
            raise ValueError("Сумма доната не может быть отрицательной")
        self.donates.append(amount)

    def total_donates(self):
        return sum(self.donates)

    def average_donate(self):
        return self.total_donates() / len(self.donates) if self.donates else 0


def print_stats(streamer):
    """Печатает основные показатели объекта Streamer."""
    print("=== Статистика стримера ===")
    print("Ник:", streamer.nick)
    print("Подписчики:", streamer.followers)
    print("Всего донатов:", streamer.total_donates())
    print("Средний донат:", streamer.average_donate())


if __name__ == "__main__":
    streamer = Streamer("exonaz", 1200)
    streamer.add_donate(500)
    streamer.add_donate(150)
    streamer.add_donate(350)
    print_stats(streamer)
