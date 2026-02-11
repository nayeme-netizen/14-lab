def f(x, res):
    y = 1.0
    while True:
        ny = 0.5 * (y + x / y)
        if abs(ny - y) < res:
            return ny
        y = ny

def f1(y, x, res):
    ny = 0.5 * (y + x / y)
    return ny if abs(ny - y) < res else f1(ny, x, res)

def main():
    x, res = float(input()), float(input())
    print(f(x, res))
    print(f1(1.0, x, res))

main()
