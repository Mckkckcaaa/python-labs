HELP = "Команды: add, list, select ПУНКТ, help, exit"


def display(records):
    for index, record in enumerate(records, 1):
        start = record["start"]
        finish = record["finish"]
        route = record["route"]
        print(f"{index}. Начало: {start}, конец: {finish}, маршрут: {route}")


def main():
    records = []
    while True:
        try:
            raw = input()
            command, *args = raw.strip().split(maxsplit=1)
            command = command.casefold()
        except ValueError:
            print("Введите команду")
            continue
        except EOFError:
            break
        if command == "exit" and not args:
            break
        if command == "add" and not args:
            try:
                start = input().strip()
                finish = input().strip()
                route = input().strip()
            except EOFError:
                print("Ошибка: неполная запись")
                break
            if not (start and finish and route.isascii() and route.isdigit()):
                print("Ошибка: некорректные поля маршрута")
                continue
            records.append({"start": start, "finish": finish, "route": route})
            records.sort(key=lambda record: int(record["route"]))
            print("Маршрут добавлен")
        elif command == "list" and not args:
            if records:
                display(records)
            else:
                print("Нет записей")
        elif command == "select":
            if not args:
                print("Укажите пункт")
                continue
            point = args[0].casefold()
            matches = [
                record for record in records
                if point in (record["start"].casefold(), record["finish"].casefold())
            ]
            if matches:
                display(matches)
            else:
                print("Совпадений нет")
        elif command == "help" and not args:
            print(HELP)
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
