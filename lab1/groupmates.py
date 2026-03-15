# -*- coding: utf-8 -*-

groupmates = [
    {
        "name": u"Дмитрий",
        "group": "2251",
        "age": 19,
        "marks": [5, 4, 5, 4, 5]
    },
    {
        "name": u"Екатерина",
        "group": "2251",
        "age": 18,
        "marks": [4, 5, 4, 5, 4]
    },
    {
        "name": u"Артем",
        "group": "2252",
        "age": 20,
        "marks": [3, 4, 3, 4, 5]
    },
    {
        "name": u"София",
        "group": "2252",
        "age": 19,
        "marks": [5, 5, 5, 5, 5]
    },
    {
        "name": u"Максим",
        "group": "2257",
        "age": 20,
        "marks": [4, 3, 4, 3, 4]
    },
    {
        "name": u"Алина",
        "group": "2257",
        "age": 19,
        "marks": [5, 4, 5, 4, 4]
    }
]

def print_students(students):
    print u"Имя студента".ljust(15), u"Группа".ljust(8), u"Возраст".ljust(8), u"Оценки".ljust(20)
    for student in students:
        print student["name"].ljust(15), student["group"].ljust(8), str(student["age"]).ljust(8), str(student["marks"]).ljust(20)
    print "\n"

def filter_students_by_avg_mark(students, min_avg_mark):
    filtered = []
    for student in students:
        avg_mark = sum(student["marks"]) / float(len(student["marks"]))
        if avg_mark >= min_avg_mark:
            filtered.append(student)
    return filtered

print u"ВСЕ СТУДЕНТЫ:"
print_students(groupmates)

print u"СТУДЕНТЫ СО СРЕДНИМ БАЛЛОМ НЕ НИЖЕ 4.5:"
best_students = filter_students_by_avg_mark(groupmates, 4.5)
print_students(best_students)

print u"СТУДЕНТЫ СО СРЕДНИМ БАЛЛОМ НЕ НИЖЕ 4.0:"
good_students = filter_students_by_avg_mark(groupmates, 4.0)
print_students(good_students)