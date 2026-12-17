import sys


def input_worker(reference_year):
    """Считать запись; при пустом поле или неверном годе вернуть None."""
    name = input("Фамилия и инициалы: ").strip()
    post = input("Должность: ").strip()
    try:
        year = int(input("Год приёма: "))
    except ValueError:
        print("Ошибка: год приёма должен быть целым числом")
        return None
    if not name or not post or not 1 <= year <= reference_year:
        print("Ошибка: заполните поля и проверьте год приёма")
        return None
    return {"name": name, "post": post, "year": year}


def sort_workers(workers):
    """Вернуть новый список по имени без учёта регистра; равные ключи устойчивы."""
    return sorted(workers, key=lambda worker: worker["name"].casefold())


def select_workers(workers, period, reference_year):
    """Вернуть новый список записей со стажем строго больше period."""
    return [worker for worker in workers if reference_year - worker["year"] > period]


def display_workers(workers):
    """Вывести все поля записей или сообщение о пустом списке."""
    if not workers:
        print("Список работников пуст")
        return
    for index, worker in enumerate(workers, 1):
        print(f"{index}. ФИО: {worker['name']}; должность: {worker['post']}; год приёма: {worker['year']}")


def display_help():
    """Показать доступные команды."""
    print("Команды: add, list, select N, help, exit")


def main():
    """Вести список работников для заданного отчётного года."""
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except (ValueError, EOFError):
        print("Ошибка: отчётный год должен быть целым от 1 до 9999")
        return 1
    workers = []
    display_help()
    while True:
        try:
            parts = input("> ").strip().split()
            if not parts:
                continue
            parts[0] = parts[0].casefold()
            match parts:
                case ["exit"]:
                    break
                case ["help"]:
                    display_help()
                case ["add"]:
                    worker = input_worker(reference_year)
                    if worker is not None:
                        workers = sort_workers([*workers, worker])
                        print("Запись добавлена")
                case ["list"]:
                    display_workers(workers)
                case ["select", text]:
                    try:
                        period = int(text)
                    except ValueError:
                        print("Ошибка: стаж должен быть целым числом")
                        continue
                    if period < 0:
                        print("Ошибка: стаж не может быть отрицательным")
                        continue
                    selected = select_workers(workers, period, reference_year)
                    if selected:
                        display_workers(selected)
                    else:
                        print("Работники с таким стажем не найдены")
                case _:
                    print("Неизвестная команда или неверное число аргументов")
        except EOFError:
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
