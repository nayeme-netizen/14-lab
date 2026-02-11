A = int(input('Введите число'))
B = int(input('Введите число'))
L = int(input('Введите число'))
N = int(input('Введите число'))

led = 2 * L + (2 * N - 1) * A + 2 * (N - 1)*B
print(led)
