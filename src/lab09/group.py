import csv
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from src.lab08.models import STUDENT_FIELDS, student_from_dict, student_to_dict, validate_student
from src.lab04.io_txt_csv import ensure_parent_dir

header = STUDENT_FIELDS

def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        save_students(path, [])

def load_students(path) -> list[dict]:
    ensure_storage(path)
    students=[]

    with Path(path).open('r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise ValueError('в CSV нет строки-заголовка')
        if set(reader.fieldnames) != set(header):
            raise ValueError(f"неверный заголовок CSV: {reader.fieldnames}, ожидается {header}")
        
        for i,row in enumerate(reader,start=2):
            if None in row:
                raise ValueError(f"строка {i}: лишние колонки")
            if None in row.values():
                raise ValueError(f"строка {i}: не хватает колонок")

            try:
                row['gpa'] = float(row['gpa'])
                students.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"строка {i}: {e}") from e
    return students

def save_students(path, students):
    path=Path(path)
    ensure_parent_dir(path)

    with path.open('w',  newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=header)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student:dict) -> None:
    validate_student(student)
    students = load_students(path)
    if any(s['fio'] == student['fio'] for s in students):
        raise ValueError(f"студент {student['fio']} уже существует")
    students.append(student_to_dict(student))
    save_students(path, students)

def list_students(path, sort_by=None) -> list[dict]:
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by not in ('fio','gpa'):
        raise ValueError(f"неизвестное поле сортировки: {sort_by} (допустимо: fio, gpa)")
    return sorted(students, key=lambda s: s[sort_by])

def find_students(path, substr: str) -> list[dict]:
    needle = substr.casefold()
    return [s for s in load_students(path) if needle in s['fio'].casefold()]

def remove_student(path, fio:str) -> int:
    students = load_students(path)
    kept = [s for s in students if s['fio']!=fio]
    removed = len(students) - len(kept)
    if removed:
        save_students(path, kept)
    return removed

def update_student(path, fio: str, **fields) -> bool:
    for key in fields:
        if key not in header:
            raise KeyError(f'неизвестное поле: {key}')

    students = load_students(path)
    for i, s in enumerate(students):
        if s['fio'] == fio:
            new = student_from_dict({**s, **fields})
            if new['fio'] != fio and any(o['fio'] == new['fio'] for o in students):
                raise ValueError(f"студент {new['fio']} уже существует")
            students[i] = new
            save_students(path, students)
            return True
        
    return False