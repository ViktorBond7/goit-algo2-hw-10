from dataclasses import dataclass


# Визначення класу Teacher з використанням dataclass
@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set
    assigned_subjects: list = None

    def __post_init__(self):
        if self.assigned_subjects is None:
            self.assigned_subjects = []


def create_schedule(subjects: dict, teachers: list[Teacher]) -> list[Teacher] | None:
    remaining_subjects = set(subjects)
    # Список для збереження призначених викладачів
    assigned_teachers = []

    while remaining_subjects:
        # Знаходимо викладача, який може викладати найбільшу кількість предметів
        best_teacher = None
        max_subjects_covered = 0

        for teacher in teachers:
            # Визначаємо кількість предметів, які може викладати цей викладач
            subjects_covered = len(
                teacher.can_teach_subjects.intersection(remaining_subjects)
            )

            if subjects_covered > max_subjects_covered:
                best_teacher = teacher
                max_subjects_covered = subjects_covered
            elif subjects_covered == max_subjects_covered and best_teacher is not None:
                # Якщо кількість однакова, вибираємо наймолодшого викладача
                if teacher.age < best_teacher.age:
                    best_teacher = teacher

        if best_teacher is None or max_subjects_covered == 0:
            # Якщо неможливо покрити предмети які залишилися, повертаємо None
            return None

        # Призначаємо викладача на відповідні предмети
        covered_subjects = best_teacher.can_teach_subjects.intersection(
            remaining_subjects
        )
        best_teacher.assigned_subjects.extend(covered_subjects)
        remaining_subjects -= covered_subjects
        assigned_teachers.append(best_teacher)

    return assigned_teachers


if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}
    # Створення списку викладачів
    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}
        ),
        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
