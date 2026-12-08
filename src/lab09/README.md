<img width="2152" height="174" alt="remove" src="https://github.com/user-attachments/assets/d3ae3814-db3e-46f4-b9e3-7c188f0dbcdc" /># Отчет по лабораторной работе №9

## Реализация функций CRUD над студентами
Все функции получают путь к CSV-файлу первым аргументом и не хранят состояние внутри себя. Каждая изменяющая операция (add, remove, update) работает по схеме загрузить → изменить в памяти → сохранить файл целиком (), потому что CSV не умеет менять одну строку на месте. Читающие операции (list, find) файл не изменяют.

### Функции
1. `ensure_storage(path)` - если файла нет, создаёт недостающие каталоги и сам файл с одной строкой-заголовком. Если файл уже есть, ничего не делает и содержимое не трогает.

2. `load_students(path)` — загружает студентов из CSV-файла, проверяет заголовок, количество колонок и корректность каждой записи. Возвращает список студентов.

3. `save_students(path, students)` — сохраняет список студентов в CSV-файл. Перед записью создаёт необходимые родительские папки, затем записывает заголовок и данные.

### CRUD
1. `add_student(path, student)` — добавляет нового студента в хранилище. Проверяет корректность данных и отсутствие студента с таким же ФИО.

2. `list_students(path, sort_by=None)` — возвращает список всех студентов. При указании sort_by сортирует записи по ФИО или среднему баллу.

3. `find_students(path, substr)` — ищет студентов по указанной подстроке в ФИО без учёта регистра.

4. `remove_student(path, fio)` — удаляет из хранилища студента с указанным ФИО и возвращает количество удалённых записей.

5. `update_student(path, fio, **fields)` — изменяет данные существующего студента. Проверяет названия переданных полей и сохраняет обновлённую запись. Возвращает True, если студент найден и изменён, и False, если студент не найден.

## Примеры
<img width="2110" height="142" alt="add" src="https://github.com/user-attachments/assets/e357b28a-4254-41f7-857b-78899cf5c106" />
<img width="2144" height="98" alt="add2" src="https://github.com/user-attachments/assets/ab0cbb59-4ecc-4c44-866f-573d405858ea" />
<img width="2152" height="72" alt="find" src="https://github.com/user-attachments/assets/a9ea46e1-dc97-4a84-9d11-4da62839d69f" />
<img width="2160" height="100" alt="list" src="https://github.com/user-attachments/assets/7977b3aa-8c4c-4089-9061-5d19637b28e7" />
<img width="2144" height="74" alt="update" src="https://github.com/user-attachments/assets/3348b157-7ef4-4a67-80b9-a1b27bfd4d3d" />
<img width="2152" height="174" alt="remove" src="https://github.com/user-attachments/assets/0130ec00-a531-40a0-963c-6e523c96b6a0" />
### Итог
<img width="1296" height="246" alt="image" src="https://github.com/user-attachments/assets/dc98efc0-e3c6-486c-99ed-454099ccb6da" />

