class Student:
    """Клас, що описує студента."""

    def __init__(self, name, grade1, grade2, grade3):
        self.name = name
        self.grade1 = grade1
        self.grade2 = grade2
        self.grade3 = grade3

    def average(self):
        """Повертає середній бал студента."""
        return (self.grade1 + self.grade2 + self.grade3) / 3

    def display(self):
        """Виводить інформацію про студента."""
        avg = self.average()
        print(f"  {self.name}: оцінки = {self.grade1}, {self.grade2}, {self.grade3} | середній бал = {avg:.1f}")


def find_best_student(students):
    """Повертає студента з найвищим середнім балом."""
    best = students[0]
    for student in students[1:]:
        if student.average() > best.average():
            best = student
    return best


def find_at_risk(students):
    """Повертає список студентів із середнім балом нижче 60."""
    result = []
    for student in students:
        if student.average() < 60:
            result.append(student)
    return result

students = [
    Student("Олександр", 85, 90, 78),
    Student("Марія", 55, 48, 62),
    Student("Дмитро", 92, 88, 95),
    Student("Анна", 40, 50, 45),
]

print("=== Журнал студентів ===")
for student in students:
    student.display()

print()
best = find_best_student(students)
print(f"Найкращий студент: {best.name} (середній бал: {best.average():.1f})")

print()
at_risk = find_at_risk(students)
if at_risk:
    print("Під загрозою відрахування:")
    for student in at_risk:
        student.display()
else:
    print("Усі студенти мають прохідний бал.")