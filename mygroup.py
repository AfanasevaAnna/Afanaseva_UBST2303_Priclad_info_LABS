# mygroup.py

groupmates = [
    {
        "name": "Артём",
        "surname": "Кузнецов",
        "exams": ["Информатика", "Математика", "История"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Софья",
        "surname": "Морозова",
        "exams": ["Философия", "Английский язык", "КТП"],
        "marks": [4, 5, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Волков",
        "exams": ["ЭЭиС", "Информатика", "Web"],
        "marks": [3, 4, 4]
    },
    {
        "name": "Полина",
        "surname": "Андреева",
        "exams": ["История", "ИС", "Философия"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Никита",
        "surname": "Соколов",
        "exams": ["Информатика", "Web", "КТП"],
        "marks": [4, 4, 3]
    },
    {
        "name": "Алина",
        "surname": "Павлова",
        "exams": ["ЭЭиС", "История", "Информатика"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Илья",
        "surname": "Тихонов",
        "exams": ["Математика", "КТП", "ИС"],
        "marks": [3, 4, 4]
    }
]

def print_students(students):
    # Заголовок таблицы
    print("Имя".ljust(12), "Фамилия".ljust(15), "Экзамены".ljust(45), "Оценки".ljust(20), "Средний балл:")
    print("-" * 100)

    # Вывод студентов
    for st in students:
        exams_str = ", ".join(st["exams"])               
        marks_str = ", ".join(map(str, st["marks"]))     
        avg = sum(st["marks"]) / len(st["marks"]) if st["marks"] else 0
        print(
            st["name"].ljust(12),
            st["surname"].ljust(15),
            exams_str.ljust(45),
            marks_str.ljust(20),
            f"{avg:.2f}"
        )


def filter_by_average(students, threshold):
    """Вернуть список студентов со средним баллом >= порога."""
    result = []
    for st in students:
        avg = sum(st["marks"]) / len(st["marks"]) if st["marks"] else 0
        if avg >= threshold:
            result.append(st)
    return result

if __name__ == "__main__":
    # 1) Вывод всех
    print("ВСЕ СТУДЕНТЫ:")
    print_students(groupmates)
    print()

    # 2) Просим у пользователя порог среднего балла и фильтруем
    try:
        value = float(input("Введите порог среднего балла (например, 4.0): ").replace(",", "."))
    except ValueError:
        print("Некорректный ввод — использую порог 0.")
        value = 0.0

    filtered = filter_by_average(groupmates, value)
    print(f"\nСТУДЕНТЫ СО СРЕДНИМ >= {value}:")
    if filtered:
        print_students(filtered)
    else:
        print("Никто не подходит под условие.")
