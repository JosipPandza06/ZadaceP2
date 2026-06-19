def brojevi(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

    for i in range(n):
        if i % 2 != 0:
            yield i

n = int(input("Unesi broj: "))

gen = brojevi(n)

for broj in gen:
    print(broj)
