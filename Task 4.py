def fibonacci(n):
    a, b = 0, 1
    while a <= n:
        yield a
        a, b = b, a + b

limit = int(input("Enter the limit: "))

for num in fibonacci(limit):
    print(num)
