# Лабораторная № 3. Работа со строками в Python

Вариант 10 во всех индивидуальных заданиях данного комплекта.
Проверено на Python 3.13.3 в VS Code. Сторонние пакеты не требуются.

[Методичка](https://drive.google.com/file/d/1xLk45xxbd88-Erl7rvc1oaugaPVVvf3I/view)

## Запуск

Выполните из корня репозитория в macOS или Linux:

```sh
python3 -m venv .venv
.venv/bin/python python-lab-03/replace_spaces.py
.venv/bin/python python-lab-03/verify.py
```

В Windows вместо `.venv/bin/python` используйте `.venv\Scripts\python.exe`.
Каждое поле вводится с новой строки. В ЛР № 4 элементы одной
последовательности вводятся на одной строке через пробел.

## Программы

- [`replace_spaces.py`](replace_spaces.py) — замена обычных пробелов
- [`remove_middle.py`](remove_middle.py) — удаление середины слова
- [`justify_text.py`](justify_text.py) — равномерное распределение пробелов
- [`individual_01.py`](individual_01.py) — поиск букв «м» и «н»
- [`individual_02.py`](individual_02.py) — поиск сочетаний «жы» и «шы»
- [`individual_03.py`](individual_03.py) — вставка перед последней «и»

[Сценарии](results/cases.json) · [Результаты](results/checks.json) · [Отладка](results/debug.txt) · [Трассировки](results/trace.json)
