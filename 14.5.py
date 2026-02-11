import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('text', nargs='?', help='Текст')  # аргумент для текста
parser.add_argument('-f', '--file', default='Task1_output.txt', help='Имя')  # имя по умолчанию
parser.add_argument('-r', '--read', action='store_true', help='Чтение имени')  # флаг для чтения

args = parser.parse_args()
user_text = input('Введите текст')
# Если передан текст, записываем его в файл
if user_text:
    with open(args.file, 'w', encoding='utf-8') as file:
        file.write(user_text)
    print(f'Текст записан в {args.file}')

# Если указан флаг -r, читаем файл
if os.path.exists(args.file):  # Проверка на существование
    with open(args.file, 'r', encoding='utf-8') as file:
        content =file.read() #Читает все содержимое файла от текущей позиции до конца
        print(content)
        lines = content.splitlines() #разделяем по строкам
        words = content.split() #разделяем по пробelam
        print(f'Количество строк:{len(lines)}')
        print(f'Количество слов:{len(words)}')
else:
    print('Файл не неайден')
