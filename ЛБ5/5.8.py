def fac_for(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def fac_while(n):
    res = 1
    while n > 0:
        res *= n
        n -= 1
    return res

def fac_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * fac_recursive(n - 1)

def main():
    N = int(input())
    res_for = fac_for(N)
    res_while = fac_while(N)
    res_recursive = fac_recursive(N)

    print(res_for, res_while, res_recursive)

main()