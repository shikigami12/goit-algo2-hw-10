from schedule import Teacher, create_schedule
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Test 1: All subjects can be covered")
print("=" * 50)
subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

teachers = [
    Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com',
            {'Математика', 'Фізика'}),
    Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com',
            {'Хімія'}),
    Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com',
            {'Інформатика', 'Математика'}),
    Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com',
            {'Біологія', 'Хімія'}),
    Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com',
            {'Фізика', 'Інформатика'}),
    Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com',
            {'Біологія'})
]

schedule = create_schedule(subjects, teachers)

if schedule:
    print("Розклад занять:")
    for teacher in schedule:
        print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
        print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}")
    print(f"\nВсього викладачів обрано: {len(schedule)}")
else:
    print("Неможливо покрити всі предмети наявними викладачами.")

print("\n\nTest 2: Not all subjects can be covered")
print("=" * 50)

subjects2 = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія', 'Географія'}

teachers2 = [
    Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com',
            {'Математика', 'Фізика'}),
    Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com',
            {'Хімія'}),
]

schedule2 = create_schedule(subjects2, teachers2)

if schedule2:
    print("Розклад занять:")
    for teacher in schedule2:
        print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років")
        print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}")
else:
    print("Неможливо покрити всі предмети наявними викладачами.")
