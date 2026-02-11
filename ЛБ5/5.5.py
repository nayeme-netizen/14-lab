import random
def f():
    A = int(input())
    B = int(input())
    s = random.randint(A, B)

    while True:
        n = int(input())
        if n == s:
            print('Число угадано')
            break
        elif n > s:
            print('Перелет')
        else:
            print('Недолет')
f()
