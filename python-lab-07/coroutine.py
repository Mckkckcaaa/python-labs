class ResetStats(Exception):
    """Запрос на сброс текущей статистики."""


def running_stats(events):
    """Выдавать (количество, сумма), пока не придёт None или закрытие."""
    count = 0
    total = 0
    try:
        while True:
            try:
                value = yield count, total
            except ResetStats:
                count = 0
                total = 0
                continue
            if value is None:
                return count, total
            count += 1
            total += value
    finally:
        events.append("сеанс завершён")


def main():
    events = []
    stats = running_stats(events)
    print(f"next: {next(stats)}")
    print(f"send(5): {stats.send(5)}")
    print(f"send(-2): {stats.send(-2)}")
    print(f"throw(ResetStats): {stats.throw(ResetStats)}")
    print(f"send(7): {stats.send(7)}")
    try:
        stats.send(None)
    except StopIteration as stop:
        print(f"send(None): StopIteration.value={stop.value}")
    print(f"События первого сеанса: {events}")
    second = running_stats(events)
    print(f"next для второго: {next(second)}")
    print(f"send(100) для второго: {second.send(100)}")
    second.close()
    print(f"next после close: {next(second, None)}")
    print(f"События двух сеансов: {events}")


if __name__ == "__main__":
    main()
