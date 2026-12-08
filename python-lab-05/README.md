# Лабораторная № 5. Работа с множествами и словарями в Python

Вариант 10 во всех индивидуальных заданиях данного комплекта.
Проверено на Python 3.13.3 в VS Code. Сторонние пакеты не требуются.

[Методичка](https://drive.google.com/file/d/1SOS5AHkd3S4LwpgHUKFc_sPhaIZ67pQz/view)

В задании 2 ключ — название раздела, значение — целое число просмотров.
В задании 3 запись содержит строковые поля `start`, `finish` и `route`.

## Запуск

Выполните из корня репозитория в macOS или Linux:

```sh
python3 -m venv .venv
.venv/bin/python python-lab-05/set_operations.py
.venv/bin/python python-lab-05/verify.py
```

В Windows вместо `.venv/bin/python` используйте `.venv\Scripts\python.exe`.
Каждое поле вводится с новой строки. В ЛР № 4 элементы одной
последовательности вводятся на одной строке через пробел.

## Программы

- [`set_operations.py`](set_operations.py) — пример операций над множествами
- [`workers.py`](workers.py) — команды списка работников
- [`vowels.py`](vowels.py) — подсчёт русских гласных
- [`common_chars.py`](common_chars.py) — общие символы
- [`school.py`](school.py) — численность классов
- [`invert_dict.py`](invert_dict.py) — инверсия словаря
- [`individual_01.py`](individual_01.py) — две формулы для четырёх множеств
- [`individual_02.py`](individual_02.py) — просмотры разделов сайта
- [`individual_03.py`](individual_03.py) — маршруты по указанному пункту

[Сценарии](results/cases.json) · [Результаты](results/checks.json) · [Отладка](results/debug.txt) · [Трассировки](results/trace.json)
