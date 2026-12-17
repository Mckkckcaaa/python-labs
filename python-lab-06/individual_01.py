def read_record():
    """Прочитать три поля заказа; некорректная запись обозначается None."""
    order = input("Номер заказа: ").strip()
    customer = input("Заказчик: ").strip()
    amount_text = input("Сумма в копейках: ").strip()
    if not (order.isascii() and order.isdecimal() and customer):
        return None
    if not (amount_text.isascii() and amount_text.isdecimal()):
        return None
    return {"order": order, "customer": customer, "amount": int(amount_text)}


def sort_records(records):
    """Вернуть новый список заказов по числовому значению номера."""
    return sorted(records, key=lambda record: int(record["order"]))


def select_records(records, customer):
    """Вернуть заказы указанного заказчика без учёта регистра."""
    normalized = customer.strip().casefold()
    return [
        record for record in records
        if record["customer"].casefold() == normalized
    ]


def display_records(records):
    """Напечатать все поля заказов и порядковые номера."""
    if not records:
        print("Список заказов пуст.")
        return
    for index, record in enumerate(records, start=1):
        rubles, kopecks = divmod(record["amount"], 100)
        print(
            f"{index}. Номер заказа: {record['order']}; "
            f"заказчик: {record['customer']}; "
            f"сумма: {rubles} руб. {kopecks:02d} коп."
        )


def main():
    records = []
    while True:
        try:
            parts = input().strip().split(maxsplit=1)
        except EOFError:
            break
        if not parts:
            continue
        command, *args = parts
        command = command.casefold()
        if command == "exit" and not args:
            break
        if command == "help" and not args:
            print("Команды: add, list, select ЗАКАЗЧИК, help, exit")
        elif command == "add" and not args:
            try:
                record = read_record()
            except EOFError:
                print("Ошибка: неполная запись.")
                break
            except ValueError:
                record = None
            if record is None:
                print("Ошибка: некорректная запись.")
            else:
                records = sort_records([*records, record])
        elif command == "list" and not args:
            display_records(records)
        elif command == "select":
            if not args:
                print("Укажите заказчика.")
            elif not records:
                display_records(records)
            else:
                selected = select_records(records, args[0])
                if selected:
                    display_records(selected)
                else:
                    print("Совпадений нет.")
        else:
            print("Неизвестная команда или неверное число аргументов.")


if __name__ == "__main__":
    main()
