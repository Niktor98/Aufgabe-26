snacks = [
    {"name": "Apfel", "category": "Obst", "vegetarian": True},
    {"name": "Käse-Sandwich", "category": "Snack", "vegetarian": True},
    {"name": "Schinken-Sandwich", "category": "Snack", "vegetarian": False},
    {"name": "Croissant", "category": "Backware", "vegetarian": True},
    {"name": "Salami-Brötchen", "category": "Backware", "vegetarian": False},
]


def find_vegetarian(snacks):
    result = []
    for snack in snacks:
        if snack["vegetarian"]:
            result.append(snack)
    return result


def find_by_category(snacks, category):
    result = []
    for snack in snacks:
        if snack["category"] == category:
            result.append(snack)
    return result


vegetarian_snacks = find_vegetarian(snacks)
category_snacks = find_by_category(snacks, "Snack")

print("Vegetarisch:")
for snack in vegetarian_snacks:
    print("-", snack["name"])

print()
print("Kategorie Snack:")
for snack in category_snacks:
    print("-", snack["name"])

backwaren = find_by_category(snacks, "Backware")

