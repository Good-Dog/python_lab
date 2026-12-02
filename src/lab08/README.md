# ЛР8
## Задание A. `models.py`
Модель Student описывает запись в виде словаря с фиксированным набором ключей, закреплённым в константе student_fields = ("fio", "birthdate", "group", "gpa")

### make_student(fio, birthdate, group, gpa) -> dict
Конструктор записи. Проверяет все четыре поля, затем возвращает словарь. У `fio` и `group` обрезаются пробелы по краям, `gpa` приводится к `float`.

### validate_student(rec) -> None
Проверяет готовый словарь. Сначала что это словарь, затем что набор ключей ровно `student_fields` (без лишних и пропущенных), затем значения теми же проверками, что в `make_student`. При ошибке бросает `ValueError`.

### student_age(rec, today=None) -> int
Возвращает количество полных лет на дату `today` (по умолчанию сегодня). Берёт разницу годов и вычитает 1, если день рождения в этом году ещё не наступил. Это определяется сравнением пар (месяц, день).


### format_student(rec) -> str
Собирает строку для вывода: фамилия, инициалы, группа в скобках, возраст и GPA с двумя знаками после запятой.

### student_to_dict(rec) -> dict
Возвращает копию записи (новый словарь). Нужна для сериализации, чтобы работа с копией не меняла исходную запись.

### student_from_dict(d) -> dict
Десериализация. Проверяет, что d это словарь и в нём есть все нужные ключи, берёт ровно ключи из `student_fields` (лишние отбрасываются), приводит `gpa` к `float` (`bool` не допускается) и прогоняет результат через `validate_student`. При любой проблеме бросает `ValueError`.

## Задание B. `serialize.py`

### students_to_json(students, path) -> None
Сохраняет список записей в JSON-файл 

### students_from_json(path) -> list[dict]
Читает JSON-файл и проверяет, что внутри массив.

### Пример работы models
<img width="1884" height="208" alt="models" src="https://github.com/user-attachments/assets/4542dfbe-af48-4a6f-9adf-80201aa36219" />

### Пример работы serialize
<img width="976" height="582" alt="serialize" src="https://github.com/user-attachments/assets/ba5ec4d3-248b-4127-a47c-e75e6ca8fa24" />
Битая версия
<img width="1886" height="212" alt="bad_serialize" src="https://github.com/user-attachments/assets/8cde453b-3931-4f7b-8386-89096881934d" />








