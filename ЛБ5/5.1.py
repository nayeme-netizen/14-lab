def print_tab(n):

    for i in range(1, 11):
        print(f'{i} * {n} = {i * n}')

n = int(input('Введите n ='))
print_tab(n)
