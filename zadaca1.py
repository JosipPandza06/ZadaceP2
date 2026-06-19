import random

r = 7
s = 7

matrica = []

for i in range(r):
    red = []
    for j in range(s):
        broj = random.randint(1, 9)
        red.append(broj)
    matrica.append(red)


print("-----Matrica------")
for red in matrica:
    print(red)

zbroj = 0

for i in range(r):
    for j in range(s):
        if i == 0 or i == r-1 or j == 0 or j == s-1:
            zbroj += matrica[i][j]


print("Zbroj elemenata na rubovima je:", zbroj)
