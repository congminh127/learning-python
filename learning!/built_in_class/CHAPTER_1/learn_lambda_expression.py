def handle(f, x):
    return f(x)
r1 = handle(lambda x: x ** 2, 5)
print(r1)
r2 = handle(lambda x: x % 2 == 0, x= 0)
print(r2)
def handle2(f, x, y):
    return f(x,y)
r3 = handle2(lambda x, y: x+y, 3 ,4)
print(r3)
r4 = handle2(lambda x, y: x*y, 2 ,3)
print(r4)
r6 = handle2(lambda x, y: x if x >y else y, 30, 4)