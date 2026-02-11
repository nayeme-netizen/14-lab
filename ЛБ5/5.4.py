def  f():
    A = int(input())
    B = int(input())

    print('Введите число')
    num = int(input())

    while not (A <= num <= B):
        print('Введите число')
        num = int(input())

    print('Число корректное')
f()
