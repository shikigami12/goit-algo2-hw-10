class Teacher:
    """
    Represents a teacher with their personal information and subjects they can teach.
    """

    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        """
        Initialize a Teacher instance.

        Args:
            first_name: Teacher's first name
            last_name: Teacher's last name
            age: Teacher's age
            email: Teacher's email address
            can_teach_subjects: Set of subjects the teacher can teach
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    """
    Creates a class schedule using a greedy algorithm for the set cover problem.

    The algorithm selects teachers to minimize the total number of teachers while
    covering all required subjects. At each step, it chooses the teacher who can
    cover the most uncovered subjects. If multiple teachers can cover the same
    number of subjects, it selects the youngest one.

    Args:
        subjects: Set of all subjects that need to be covered
        teachers: List of Teacher objects available for assignment

    Returns:
        List of teachers with assigned subjects if all subjects can be covered,
        None otherwise
    """
    uncovered_subjects = subjects.copy()
    selected_teachers = []

    while uncovered_subjects:
        best_teacher = None
        subjects_covered = set()

        for teacher in teachers:
            can_cover = teacher.can_teach_subjects & uncovered_subjects

            if not can_cover:
                continue

            if (best_teacher is None or
                len(can_cover) > len(subjects_covered) or
                (len(can_cover) == len(subjects_covered) and teacher.age < best_teacher.age)):
                best_teacher = teacher
                subjects_covered = can_cover

        if best_teacher is None:
            return None

        best_teacher.assigned_subjects = subjects_covered
        selected_teachers.append(best_teacher)
        uncovered_subjects -= subjects_covered
        teachers.remove(best_teacher)

    return selected_teachers


if __name__ == '__main__':
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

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
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
