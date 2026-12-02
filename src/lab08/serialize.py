from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

import json
from src.lab08.models import student_from_dict, student_to_dict

def students_to_json(students: list[dict], path: str) -> None:
    valid_students = [student_to_dict(student) for student in students]
    
    with open(path, "w", encoding="utf-8") as f:
        json.dump(valid_students, f, ensure_ascii=False, indent=2)

def students_from_json(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Ошибка при чтении JSON: {e}")
        
    if not isinstance(data, list):
        raise ValueError("Ожидался JSON-массив записей студентов.")

    students = []
    for number, student in enumerate(data, start=1):
        try:
            students.append(student_from_dict(student))
        except ValueError as e:
            raise ValueError(f"Ошибка в записи {number}: {e}") from e
        
    return students

if __name__ == "__main__":
    students = students_from_json("data/lab08/students_input.json")
    students_to_json(students, "data/lab08/students_output.json")

    try:
        students_from_json("data/lab08/students_bad.json")
    except ValueError as e:
        print(f"Ошибка: {e}")
