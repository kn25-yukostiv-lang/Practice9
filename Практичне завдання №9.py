x = int(input("Введіть x: "))
y = int(input("Введіть y: "))

d = y - x

if d == 0:
    print("Мінімальна кількість кроків:", 0)
else:
    n = 0
    while True:
        if n * n >= d:
            ans = 2 * n - 1
            break
        elif n * n + n >= d:
            ans = 2 * n
            break
        n += 1

    print("Мінімальна кількість кроків:", ans)