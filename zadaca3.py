studenti = [
    ("Ema", "Kovačević", 45),
    ("Luka", "Perković", 72),
    ("Mia", "Barišić", 91),
    ("Ivan", "Jukić", 55),
    ("Lea", "Vuković", 38),
    ("Petar", "Radić", 68),
    ("Sara", "Marković", 95),
    ("Ante", "Šimić", 80),
    ("Iva", "Horvat", 50),
    ("Martina", "Knezović", 50),
    ("Stjepan", "Grgić", 100)
]

studenti = sorted(studenti, key=lambda x: x[1])

print("Sortirano po prezimenima:")
print("")
for s in studenti:
    print(s[0], s[1], s[2])

print("")
print("")
rang = {}
rang["Nedovoljan"] = 0
rang["Dovoljan"] = 0
rang["Dobar"] = 0
rang["Vrlodobar"] = 0
rang["Izvrstan"] = 0

for s in studenti:
    bodovi = s[2]
    if bodovi < 50:
        rang["Nedovoljan"] = rang["Nedovoljan"] + 1
    elif bodovi < 65:
        rang["Dovoljan"] = rang["Dovoljan"] + 1
    elif bodovi < 80:
        rang["Dobar"] = rang["Dobar"] + 1
    elif bodovi < 90:
        rang["Vrlodobar"] = rang["Vrlodobar"] + 1
    else:
        rang["Izvrstan"] = rang["Izvrstan"] + 1

print("Bodovni rang:")
print("")
for r in rang:
    print(r, ":", rang[r], "studenata")

print("")
print("")
