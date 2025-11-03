def process_files():
    # Файлы для обработки
    filenames = ['1.txt', '2.txt', '3.txt']

    # Структура для хранения имени файла, количества строк и самих строк
    file_data = []

    # Читаем каждый файл и сохраняем данные
    for filename in filenames:
        with open(filename, 'r', encoding='utf-8') as file:
            data = file.readlines()
            num_lines = len(data)
            file_data.append((filename, num_lines, data))

    # Сортируем файлы по количеству строк
    file_data.sort(key=lambda x: x[1])

    # Запись в итоговый файл
    with open('output.txt', 'w', encoding='utf-8') as outfile:
        for filename, num_lines, data in file_data:
            # Выводим имя файла и количество строк
            outfile.write(f'{filename}\n')
            outfile.write(f'{num_lines}\n')
            # Выводим содержимое файла
            outfile.writelines(data)


process_files()