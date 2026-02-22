import random
def select_task():
    task = input("виберіть задавдання: 1-3 ")
    match task:
        case "1":
            task1()
        case "2":
            task2()
        case "3":
            task3()
        case "exit":
            exit()
        case _:
            print("невірний вибір, спробуйте ще раз")
            select_task()
def task1():
    numbers_str = input("Введіть числа через пробіл: ").split()
    numbers = [int(n) for n in numbers_str]
    seen = set()
    result = []
    for n in numbers:
        if n not in seen:
            result.append(n)
            seen.add(n)
    print(f"Список без повторів: {result}")
def task2():
    n = [random.randint(1, 20) for _ in range(10)]
    n2 = [random.randint(1, 20) for _ in range(10)]
    print(f"Перший список: {n}")
    print(f"Другий список: {n2}")
    s = input("1 - знайти спільні елементи, 2 - знайти різницю, 3 об'єднати списки: ")
    match s:
        case "1":
            common = set(n) & set(n2)
            print(f"Спільні елементи: {common}")
        case "2":
            difference = set(n) - set(n2)
            print(f"Різниця: {difference}")
        case "3":
            union = set(n) | set(n2)
            print(f"Об'єднання списків: {union}")
        case _:
            print("невірний вибір, спробуйте ще раз")
            task2()
def task3():
    s1 = input("Введіть перше слово: ")
    s2 = input("Введіть друге слово: ")
    if sorted(s1) == sorted(s2):
        print("Це анаграми!")
    else:
        print("Це не анаграми.")
while True:
    select_task()