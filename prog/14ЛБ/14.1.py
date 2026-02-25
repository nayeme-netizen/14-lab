import argparse

parser = argparse.ArgumentParser(description='Запись') #позиционный аргумент
parser.add_argument('text',nargs='?', help = 'Текст для записи') # Добавили аргумент "text" (позиционные аргумент наргс, делает агрумент необезательным для командной строки)

user_text = input('Введите текст')
args = parser.parse_args() # Запускаем парсер и извлекаем значение аргумента

#запись текста в файл
with open('Task1_output.txt', 'w', encoding='utf-8') as file:
    file.write(user_text)
print(f'Текст записан')
