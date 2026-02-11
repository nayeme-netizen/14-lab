def f():
    N = int(input())
    if N == 0:
        print(0)
        return
    num_tem = int(input())
    count = 1
    for i in range(N -1):
        tem = int(input())
        if tem < num_tem:
            num_tem = tem
            count = 1
        elif tem == num_tem:
            count += 1
    print(count)

f()
