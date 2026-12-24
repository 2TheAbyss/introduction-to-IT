for age, has_access in [(19, True), (17, True), (20, False), (16, False)]:
    print(f"Возраст: {age}")
    print(f"Допуск имеется: {has_access}")
    if age >= 18 and has_access:
        print("Доступ разрешён")
    else:
        print("Доступ запрещён")
    print("-" * 24)
