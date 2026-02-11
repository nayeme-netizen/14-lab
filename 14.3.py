import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument('text',nargs='?', help='Текст') #агрумент для текста
parser.add_argument('-f','--file',default='Task1_output.txt', help='Имя') #имя по умолчанию, задание его

args = parser.parse_args() # Запускаем парсер и извлекаем значение аргумента

#запрос через инпут
user_text = args.text if args.text else input('Введите текст')

#провека на ошибки и определение формату
if not user_text.strip():
    print('Error')#завершение программы после ошибки
else:
    with open('Task1_output.txt', 'w', encoding='utf-8') as file:
        file.write(user_text)
    print(f'Текст записан')

