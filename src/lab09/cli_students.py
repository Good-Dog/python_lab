import argparse
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from src.lab08.models import make_student, format_student
from src.lab09.group import ensure_storage, add_student, list_students, find_students, remove_student, update_student

def fail(message):
    print(f"Ошибка: {message}", file=sys.stderr)
    raise SystemExit(1)

def main():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--db', default='data/lab09/students.csv', help=f'путь к csv-хранилищу, по умолчанию: {'data/lab09/students.csv'}')

    parser = argparse.ArgumentParser(description="Утилита для хранилища студентов (CSV)")
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser('add', parents=[common], help='добавить студента')
    p.add_argument('--fio', required=True, help='ФИО студента')
    p.add_argument('--birthdate', required=True, help='дата рождения')
    p.add_argument('--group', required=True, help='группа')
    p.add_argument('--gpa', type=float, required=True, help='средний балл от 0 до 5')

    p = sub.add_parser('list', parents=[common], help='вывести всех студентов')
    p.add_argument('--sort',choices=['fio','gpa'],help='сортировка по ФИО или среднему баллу')

    p = sub.add_parser('find', parents=[common], help='найти студента')
    p.add_argument('--q', required=True, help='подстрока для поиска')

    p = sub.add_parser('remove', parents=[common], help='удалить студента')
    p.add_argument('--fio', required=True, help='ФИО удаляемого студента')

    p = sub.add_parser('update', parents=[common], help='изменить данные студента')
    p.add_argument('--fio', required=True, help='ФИО студента, чьи данные меняем')
    p.add_argument("--gpa", type=float, help="новый средний балл")
    p.add_argument("--group", help="новая группа")
    p.add_argument("--birthdate", help="новая дата рождения")

    args = parser.parse_args()

    if args.cmd is None:
        parser.error("укажите подкоманду: add, list, find, remove, update")

    try:
        ensure_storage(args.db)
        if args.cmd == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.cmd == "list":
            students = list_students(args.db, args.sort)
            if not students:
                print("Студентов нет")
            for s in students:
                print(format_student(s))

        elif args.cmd == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("Ничего не найдено")
            for s in students:
                print(format_student(s))

        elif args.cmd == "remove":
            print(f"Удалено записей: {remove_student(args.db, args.fio)}")

        elif args.cmd == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if not fields:
                parser.error("укажите хотя бы одно поле для изменения: --fio, --gpa, --group или --birthdate")
            if update_student(args.db, args.fio, **fields):
                print(f"Обновлено: {args.fio}")
            else:
                fail(f"студент не найден: {args.fio}")
    except KeyError as e:
        fail(e.args[0])
    except (ValueError, FileNotFoundError) as e:
        fail(e)

if __name__ == '__main__':
    main()