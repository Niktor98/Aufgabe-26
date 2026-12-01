tasks = [
    {"title": "README lesen", "done": True, "minutes": 15},
    {"title": "Python üben", "done": False, "minutes": 25},
    {"title": "Notizen ordnen", "done": True, "minutes": 20},
    {"title": "Aufgabe committen", "done": False, "minutes": 35},
]


def count_completed(tasks):
    count = 0
    for task in tasks:
        if task["done"]:
            count += 1
    return count


def calculate_total_minutes(tasks):
    total = 0
    for task in tasks:
        total += task["minutes"]
    return total


def calculate_open_minutes(tasks):
    total = 0
    for task in tasks:
        if not task["done"]:
            total += task["minutes"]
    return total


print("Erledigte Aufgaben:", count_completed(tasks))
print("Zeit für alle Aufgaben:", calculate_total_minutes(tasks), "Minuten")
print("Zeit für offene Aufgaben:", calculate_open_minutes(tasks), "Minuten")

print(count_completed([]))
print(calculate_total_minutes([]))
print(calculate_open_minutes([]))
