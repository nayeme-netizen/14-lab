def f(N):
    d = 64
    while d >= 1:
        if N >= d:
            count = N // d
            print(f'{d} - {count}')
            N %= d
        d //= 2
N = int(input())
f(N)