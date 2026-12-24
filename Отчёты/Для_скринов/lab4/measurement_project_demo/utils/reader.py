def read_numbers(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [float(line.strip()) for line in file if line.strip()]
    except FileNotFoundError:
        print(f"Ошибка (FileNotFoundError): файл '{file_path}' не найден.")
        return []
    except ValueError as e:
        print(f"Ошибка (ValueError): файл содержит некорректные данные: {e}")
        return []
