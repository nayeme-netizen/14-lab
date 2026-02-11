def f(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

def f1(a, b):
    if a == b:
        return a
    elif a > b:
        return f1(a - b, b)
    else:
        return f1(a, b - a)


a = int(input())
b = int(input())
print(f' nod({a} {b}) = {f(a, b)}')
print(f' nod({a} {b}) = {f1(a, b)}')
