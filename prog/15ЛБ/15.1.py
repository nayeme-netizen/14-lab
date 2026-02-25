import os  # Импортируем модуль для работы с операционной системой (файлы, пути)
import datetime  # Импортируем модуль для работы с датой и временем

def file_manager(): # Функция простого файлового менеджера
    print( # Выводим список доступных команд
        'список комманд: \n create (создание файла) \n delete (удаление файла) \n read (чтение файла) \n edit (добавление текста) \n search (поиск файла) \n exit(остановка программы) ')

    while True:  # Бесконечный цикл для постоянной работы программы
        command = input('Введите команду ').strip().lower() # Получаем команду от пользователя, убираем пробелы и приводим к нижнему регистру
        if command == 'exit':
            break  # Выход из цикла и завершение программы
        elif command == 'create': # Команда для создания нового файла
            filename = input('Введите имя файла ')
            try: # Режим 'x' - создает новый файл, если файл уже существует - возникает ошибка # encoding='utf-8' для поддержки русского языка
                with open(filename, 'x', encoding='utf-8') as f:
                    pass  # Ничего не записываем, просто создаем пустой файл
                print(f'файл {filename} создан')
            except FileExistsError:
                print("Ошибка, файл уже существует") # Ошибка возникает, если файл с таким именем уже существует

        elif command == 'delete': # Команда для удаления файла
            filename = input('введите имя файла для удаления ')

            if os.path.exists(filename) and os.path.isfile(filename): # Проверяем существует ли объект по указанному пути И является ли он файлом
                os.remove(filename)  # Удаляем файл
                print(f'Файл {filename} удален')
            else:
                print('Файл не найден или это директория')

        elif command == 'read': # Команда для чтения содержимого файла
            filename = input('Введите имя файла ')
            try:
                with open(filename, 'r', encoding='utf-8') as f: # Режим 'r' - открываем файл для чтения
                    print('Содержание файла:')
                    print(f.read())  # Читаем и выводим все содержимое файла
            except FileNotFoundError: # Ошибка если файл не существует
                print('Файл не существует')
            except IsADirectoryError: # Ошибка если попытались открыть папку как файл
                print('это директория а не файл')

        elif command == 'edit': # Команда для добавления текста в файл
            filename = input('Введите имя файла ')
            text = input('Введите текст для добавления ')
            try: # Режим 'a' (append) - открываем файл для добавления в конец # Если файл не существует - будет ошибка
                with open(filename, 'a', encoding='utf-8') as f:
                    f.write(text + '\n')  # Добавляем текст и переводим строку
                    print('текст успешно добавлен')
            except FileNotFoundError:
                print('Ошибка файл не найден ')

        elif command == 'search': # Команда для поиска файлов по имени или расширению
            path = input('Где искать? Введите . для текущей папки ')
            query = input('введите часть названия или расширения ').lower()
            # os.walk рекурсивно проходит по всем папкам и подпапкам
            # root - текущая папка, dirs - список подпапок, files - список файлов
            for root, dirs, files in os.walk(path):
                for file in files:  # Перебираем все файлы в текущей папке # Проверяем содержит ли имя файла (в нижнем регистре) искомый текст
                    if query in file.lower():  # Формируем полный путь к файлу
                        full_path = os.path.join(root, file) # Получаем статистику файла (размер, время создания и т.д.)
                        stats = os.stat(full_path) # Размер файла в байтах
                        size = stats.st_size
                        # st_mtime - время последнего изменения (в секундах от 1970 года)
                        # fromtimestamp преобразует в datetime объект
                        # strftime форматирует дату в читаемый вид
                        mtime = datetime.datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M')
                        print(f'{file} | {size:} | {mtime}') # Выводим информацию о найденном файле

# Запускаем функцию файлового менеджера
file_manager()