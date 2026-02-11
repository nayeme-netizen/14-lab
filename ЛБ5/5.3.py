def f():
   z = int(input())
   sum = 0
   for i in range(1, z + 1):
       sum += i
   ts = 0
   for i in range(z - 1):
       ts += int(input())
   return sum - ts
print(f())



